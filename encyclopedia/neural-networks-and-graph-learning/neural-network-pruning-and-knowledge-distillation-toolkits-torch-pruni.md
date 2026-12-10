# Neural network pruning and knowledge-distillation toolkits (Torch-Pruning, NNI, Model Optimizer, TextBrewer)

*Family: [Neural networks and graph learning](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-10*

Makes a trained network smaller or cheaper to run by removing weights, channels, heads or layers, or by training a smaller student model to copy a larger teacher.

**Uses:** physically removing channels from a CNN so it runs faster on a laptop GPU; pruning attention heads and MLP width of a small language model before quantising it; distilling a large teacher classifier into a student that fits a phone or browser; searching for a cheaper architecture under a memory budget; applying a teacher-student loss to a fine-tuned NLP model with a few lines of config

## State of play

Structural pruning, which removes whole channels or heads so the saved model is genuinely smaller, is now handled by general libraries such as Torch-Pruning for PyTorch models. NVIDIA's Model Optimizer covers pruning (for example the Minitron recipe for language models), distillation and quantisation in one package and exports to TensorRT-LLM, TensorRT, vLLM and SGLang. Intel's Neural Compressor offers pruning and quantisation for CPU-first deployment. Distillation toolkits range from research-oriented configuration frameworks to LLM-focused tools such as Arcee's DistillKit. Several older toolkits such as TextBrewer and NNI have not seen recent releases, and Neural Magic's SparseML is now marked deprecated on PyPI. Unstructured one-shot methods for large language models, such as SparseGPT and Wanda, are published as methods with papers rather than as maintained general toolkits.

## What's still missing

Pruned models usually need a distillation or fine-tuning pass to recover accuracy, and that step still needs a lot of compute. Many toolkits are tied to one framework or one vendor's runtime. Licence terms vary a lot between toolkits and between the papers' reference code, so the licence of each method's code should be checked before reuse.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Intel Neural Compressor](#intel-neural-compressor) | library | ? | ? | cpu, nvidia, amd | Apache-2.0 | active |
| [Minitron pruning and distillation recipe](#minitron-pruning-and-distillation-recipe) | classical-method | ? | ? | nvidia | unknown (method described in a paper; code is in NVIDIA Model Optimizer) | active |
| [NVIDIA Model Optimizer (ModelOpt)](#nvidia-model-optimizer-modelopt) | library | ? | ? | nvidia | Apache-2.0 | active |
| [Torch-Pruning](#torch-pruning) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [torchdistill](#torchdistill) | library | ? | ? | cpu, nvidia | MIT | active |
| [DistillKit (Arcee AI)](#distillkit-arcee-ai) | library | ? | ? | nvidia | unknown (a third-party index lists AGPL-3.0; the repository licence file was not confirmed) | stale |
| [LLM-Pruner](#llm-pruner) | library | ? | ? | cpu, nvidia | unknown (paper; code licence not confirmed) | stale |
| [Microsoft NNI (Neural Network Intelligence)](#microsoft-nni-neural-network-intelligence) | library | ? | ? | cpu, nvidia | MIT | stale |
| [SparseGPT](#sparsegpt) | classical-method | ? | ? | nvidia | unknown (method paper; reference code licence not confirmed) | stale |
| [SparseML (Neural Magic)](#sparseml-neural-magic) | library | ? | ? | cpu, nvidia | Apache-2.0 | superseded |
| [TextBrewer](#textbrewer) | library | ? | ? | cpu, nvidia | Apache-2.0 | stale |
| [Wanda (pruning by weights and activations)](#wanda-pruning-by-weights-and-activations) | classical-method | ? | ? | nvidia | unknown (method paper; reference code licence not confirmed) | stale |

## Entries

### Intel Neural Compressor

**library** · by Intel · memory need unknown · runs on cpu, nvidia, amd · licence: Apache-2.0 · released unknown · active

- **What it does:** A toolkit for quantisation, pruning and distillation of models in PyTorch, TensorFlow and ONNX, aimed mainly at Intel hardware.
- **Good at:** CPU-oriented deployment, with recipes for low-precision and sparse models.
- **Weak at:** The project's own notes say GPU and AMD CPU support has limited testing.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/intel/neural-compressor) · [Home](https://intel.github.io/neural-compressor/)

### Minitron pruning and distillation recipe

**classical-method** · by NVIDIA · memory need unknown · runs on nvidia · licence: unknown (method described in a paper; code is in NVIDIA Model Optimizer) · released 2024 · active

- **What it does:** Prunes width and depth of a language model using importance estimates, then recovers accuracy with knowledge distillation from the original model.
- **Good at:** Shrinking a larger language model to a smaller one while reusing much of its training.
- **Weak at:** Needs a distillation dataset and training compute; described as a recipe rather than a one-line command.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2408.11796) · [Home](https://nvidia.github.io/Model-Optimizer/guides/3_pruning.html)

### NVIDIA Model Optimizer (ModelOpt)

**library** · by NVIDIA · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2026-12 · active

- **What it does:** A unified library for pruning, distillation, quantisation, sparsity and speculative decoding, with an mtp.prune API that includes the Minitron and Puzzletron pruning methods.
- **Good at:** Producing optimised checkpoints for TensorRT-LLM, TensorRT, vLLM and SGLang from PyTorch or ONNX models.
- **Weak at:** Strongest on NVIDIA GPUs and its own export targets. Pruning recipes for large models need a lot of compute for the recovery step.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/NVIDIA/Model-Optimizer) · [Paper](https://arxiv.org/abs/2408.11796) · [Home](https://nvidia.github.io/Model-Optimizer/)
- **Popularity:** 5,715 GitHub stars · licence on record: Apache-2.0

### Torch-Pruning

**library** · by VainF · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released unknown · active

- **What it does:** A structural pruning library for PyTorch that builds a dependency graph so coupled layers, such as those joined by skip connections, are pruned together and the saved model is physically smaller.
- **Good at:** Pruning CNNs, vision transformers, detectors and some LLMs with one API, and saving a smaller architecture rather than a masked one.
- **Weak at:** Pruned models still need fine-tuning to recover accuracy. The dependency graph requires autograd to stay enabled while it is built.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/VainF/Torch-Pruning) · [Home](https://pypi.org/project/torch-pruning/)

### torchdistill

**library** · by Yoshitomo Matsubara (community) · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2026-08 · active

- **What it does:** A configuration-driven knowledge-distillation framework for PyTorch models that keeps teacher and student training settings in YAML files.
- **Good at:** Reproducing published distillation setups from configuration files, with logs and trained models provided by the project.
- **Weak at:** Framework learning curve from its configuration format; mostly vision-oriented examples.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/yoshitomo-matsubara/torchdistill) · [Home](https://pypi.org/project/torchdistill/)

### DistillKit (Arcee AI)

**library** · by Arcee AI · memory need unknown · runs on nvidia · licence: unknown (a third-party index lists AGPL-3.0; the repository licence file was not confirmed) · released 2024-08 · stale

- **What it does:** A toolkit for distilling large language models with online and offline workflows and logit compression.
- **Good at:** Distilling a larger instruct model into a smaller one with a small set of scripts.
- **Weak at:** Licence must be confirmed from the repository before use. No release evidence after 2024 was found in the sources read.
- **What people say:** One commenter points to DistillKit as a project that walks through LLM distillation step by step, as a way to check that the technique works.
- **Links:** [Repo](https://github.com/arcee-ai/DistillKit) · [Home](https://docs.arcee.ai/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49421979)

### LLM-Pruner

**library** · by community (academic authors) · memory need unknown · runs on cpu, nvidia · licence: unknown (paper; code licence not confirmed) · released 2023-05 · stale

- **What it does:** A structural pruning method for large language models that removes coupled groups of weights and then recovers quality with a short fine-tune.
- **Good at:** Producing smaller dense models that keep the standard architecture.
- **Weak at:** Needs a recovery fine-tune. Newer structural methods have since been published.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2305.11627)

### Microsoft NNI (Neural Network Intelligence)

**library** · by Microsoft · memory need unknown · runs on cpu, nvidia · licence: MIT · released 2023-09 · stale

- **What it does:** An AutoML toolkit with pruning, quantisation, distillation and architecture search modules, plus hyperparameter tuning.
- **Good at:** Running several compression or search experiments with one configuration system.
- **Weak at:** The latest PyPI release dates from September 2023, so compatibility with newer PyTorch versions should be tested first.
- **What people say:** One thread reports that the NNI web UI shows nothing once a trial finishes and asks where to find the output afterwards.
- **Links:** [Home](https://nni.readthedocs.io/en/stable/)
- **Discussion:** [1](https://stackoverflow.com/questions/58190002)

### SparseGPT

**classical-method** · by IST Austria (academic authors) · memory need unknown · runs on nvidia · licence: unknown (method paper; reference code licence not confirmed) · released 2023-01 · stale

- **What it does:** A one-shot method that removes weights from large language models layer by layer, using second-order information to choose which weights to zero.
- **Good at:** Pruning a large model to a sparse pattern without retraining it from scratch.
- **Weak at:** Mostly used as a research baseline. Its speed-up depends on sparse kernels in the runtime.
- **What people say:** Commenters report that SparseGPT pruning behaves differently across models. One says that on LLaMA, pruning beyond a modest share of weights caused significant losses, while OPT and BLOOM tolerated it better. Another recalls it removing a large share of parameters with little accuracy loss.
- **Links:** [Paper](https://arxiv.org/abs/2301.00774)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35806723) · [2](https://news.ycombinator.com/item?id=40358515)

### SparseML (Neural Magic)

**library** · by Neural Magic (now part of Red Hat) · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-06 · superseded

- **What it does:** A library that applies sparsification and quantisation recipes to PyTorch and Keras models with a few lines of code.
- **Good at:** Reusing published recipes for sparse models that run on CPU runtimes.
- **Weak at:** Marked deprecated on PyPI, so new work should use a successor toolkit.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/neuralmagic/sparseml) · [Home](https://neuralmagic.com/)

### TextBrewer

**library** · by HFL (project homepage) · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-12 · stale

- **What it does:** A PyTorch knowledge-distillation toolkit for NLP models that trains a student from a teacher with configurable losses and intermediate-layer matching.
- **Good at:** Distilling BERT-style encoders into smaller students with a short configuration.
- **Weak at:** The latest PyPI release dates from 2020, so it predates current transformer libraries and recent distillation methods.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/textbrewer/)

### Wanda (pruning by weights and activations)

**classical-method** · by community (academic authors) · memory need unknown · runs on nvidia · licence: unknown (method paper; reference code licence not confirmed) · released 2023-06 · stale

- **What it does:** A one-shot pruning method for large language models that scores each weight by its magnitude times the norm of its input activation, with no weight update.
- **Good at:** Fast pruning without a training step, with a simple scoring rule.
- **Weak at:** Unstructured sparsity needs runtime support to become faster; accuracy loss rises at high sparsity.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2306.11695)

## Where to watch

- <https://pypi.org/project/torch-pruning/>
- <https://github.com/VainF/Torch-Pruning>
- <https://nvidia.github.io/Model-Optimizer/>
- <https://intel.github.io/neural-compressor/>
- <https://nni.readthedocs.io/en/stable/>
- <https://docs.arcee.ai/>
