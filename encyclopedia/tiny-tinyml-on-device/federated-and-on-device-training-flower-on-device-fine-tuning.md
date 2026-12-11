# Federated and on-device training (Flower, on-device fine-tuning)

*Family: [Tiny, TinyML & on-device](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Trains or fine-tunes models where the data lives (phones, edge boxes, laptops), either by averaging updates from many clients or by running the optimiser on the device itself.

**Uses:** privacy-preserving training across hospitals, banks or devices; personalising a model on a phone or Mac; LoRA fine-tuning of small LMs on a laptop; training under a few hundred KB on microcontrollers

## State of play

Federated learning has settled around a handful of open frameworks: Flower (framework-agnostic, Oxford origin, Apache-2.0), NVIDIA FLARE, OpenFL, FATE, TensorFlow Federated and FedML, plus privacy tools such as Opacus for differential privacy. Real adoption is mostly cross-silo (a few organisations) rather than millions of phones; cross-device remains hard because of heterogeneity and dropout, as Flower's own launch discussion noted. True on-device fine-tuning has become practical mainly on laptops and Macs (LoRA through MLX or Unsloth) rather than phones, while research code such as MIT's tiny-training (256 KB MCU training) and MeZO (forward-only fine-tuning) shows memory-lean routes. Reproducibility is a recurring complaint across issue trackers for both FL benchmarks and forward-only fine-tuning.

## What's still missing

On-device fine-tuning on phones and MCUs has no maintained open end-to-end toolkit; cross-device federated learning at scale is mostly simulation. Federated LLM fine-tuning exists but needs substantial hardware per client.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [FATE](#fate) | library | 8 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [FedML](#fedml) | library | 4 GB | ≤16 GB | cpu, nvidia, phone | Apache-2.0 | maintained |
| [Flower](#flower) | library | 2 GB | ≤16 GB | cpu, nvidia, apple, phone, mcu | Apache-2.0 | active |
| [mlx-lm (LoRA fine-tuning on Apple silicon)](#mlx-lm-lora-fine-tuning-on-apple-silicon) | library | 8 GB | ≤16 GB | apple | MIT | active |
| [NVIDIA FLARE (NVFlare)](#nvidia-flare-nvflare) | library | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Opacus](#opacus) | library | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [OpenFL](#openfl) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [TensorFlow Federated](#tensorflow-federated) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Unsloth (on-device-class LoRA training)](#unsloth-on-device-class-lora-training) | library | 6 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 | active |
| [FedScale](#fedscale) | library | 8 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [MeZO (memory-efficient zeroth-order fine-tuning)](#mezo-memory-efficient-zeroth-order-fine-tuning) | library | 8 GB | ≤16 GB | nvidia | MIT | stale |
| [tiny-training (On-Device Training Under 256KB Memory)](#tiny-training-on-device-training-under-256kb-memory) | library | 0 MB | ≤16 GB | mcu | MIT | stale |

## Entries

### FATE

**library** · by FederatedAI (WeBank-led community) · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019 · active

- **What it does:** An industrial-grade federated learning framework covering secure multi-party computation, homomorphic encryption and federated LLM recipes.
- **Good at:** Cross-company deployments with a heavy security stack.
- **Weak at:** Heavy installation; docs and community are partly in Chinese.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/FederatedAI/FATE)
- **Popularity:** 6,112 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FATE (Federated AI Technology Enabler) is the world's first industrial grade federated learning open source framework to enable enterprises and institutions to collaborate on data while protecting data security and privacy.” “It implements secure computation protocols based on homomorphic encryption and multi-party computation (MPC).” [source](https://github.com/FederatedAI/FATE)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Supporting various federated learning scenarios, FATE now provides a host of federated learning algorithms, including logistic regression, tree-based algorithms, deep learning and transfer learning.” [source](https://github.com/FederatedAI/FATE)

### FedML

**library** · by FedML / TensorOpera · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** A unified library for federated and distributed training and serving across cloud, GPU clusters and edge/mobile devices.
- **Good at:** Wide simulation and deployment modes in one library.
- **Weak at:** Commercial platform focus; reproducibility questions in older benchmark scripts.
- **What people say:** An early issue reports FedAvg accuracy stuck far below the benchmark on CIFAR-10 and the maintainers said their numbers came from the distributed version, not the standalone one.
- **Links:** [Repo](https://github.com/FedML-AI/FedML)
- **Discussion:** [1](https://github.com/FedML-AI/FedML/issues/115)
- **Popularity:** 4,070 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35285897) · [2](https://news.ycombinator.com/item?id=35271627) · [3](https://news.ycombinator.com/item?id=35270602) · [4](https://news.ycombinator.com/item?id=35267365) · [5](https://news.ycombinator.com/item?id=35267272) · [6](https://news.ycombinator.com/item?id=35266949)

### Flower

**library** · by Flower Labs · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, mcu · licence: Apache-2.0 · released 2020 · active

- **What it does:** A framework-agnostic federated learning library (PyTorch, TensorFlow, scikit-learn, JAX, Hugging Face Transformers, TFLite and others) with simulation, deployment and mobile client examples.
- **Good at:** Prototyping an FL system in simulation then moving to real clients; broad framework support and active community.
- **Weak at:** Real cross-device deployments still face heterogeneity and orchestration work; large-model FL needs a lot of hardware.
- **What people say:** On launch threads commenters ask what federated means and how it would let a SaaS firm learn across tenants without sharing data, while another quotes the scale/heterogeneity problems of research simulators that Flower targets.
- **Links:** [Repo](https://github.com/flwrlabs/flower) · [Home](https://flower.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=30829002)
- **Popularity:** 7,234 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Flower (flwr) is a framework for building federated AI systems.” [source](https://github.com/flwrlabs/flower)

### mlx-lm (LoRA fine-tuning on Apple silicon)

**library** · by Apple MLX team · needs about 8 GB of memory (estimate) · runs on apple · licence: MIT · released 2023-12 · active

- **What it does:** Runs and fine-tunes (LoRA/QLoRA) LLMs locally on Macs with unified memory, making on-device personalisation of 1-8B models practical.
- **Good at:** On-device LoRA of small models on a laptop without a discrete GPU.
- **Weak at:** Apple-only; tracker threads ask for batching and caching improvements for newer models.
- **What people say:** Open issues request vLLM-like parallel batching and memory offload for constrained Macs, which shows people pushing it beyond comfort.
- **Links:** [Repo](https://github.com/ml-explore/mlx-lm)
- **Discussion:** [1](https://github.com/ml-explore/mlx-lm/issues/178)
- **Popularity:** 7,819 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50013940) · [2](https://news.ycombinator.com/item?id=49965215) · [3](https://news.ycombinator.com/item?id=49524757)

### NVIDIA FLARE (NVFlare)

**library** · by NVIDIA · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2021 · active

- **What it does:** An FL runtime for building secure federated applications across organisations with provisioning, privacy filters and PyTorch/TensorFlow/XGBoost workflows.
- **Good at:** Cross-silo FL with enterprise-style provisioning and admin.
- **Weak at:** Heavier operational setup than Flower for quick experiments.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/NVIDIA/NVFlare)
- **Popularity:** 1,020 GitHub stars · licence on record: Apache-2.0

### Opacus

**library** · by Meta PyTorch · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020 · active

- **What it does:** Trains PyTorch models with differential privacy, often combined with FL for privacy guarantees.
- **Good at:** Adding per-sample gradient clipping and noise with little code change.
- **Weak at:** Slower and more memory-hungry than ordinary training; accuracy costs from the privacy budget.
- **What people say:** One thread asks how DPSGD noise fits into federated training with Opacus. Another reports a RecursionError when wrapping a PyTorch Lightning model with the PrivacyEngine.
- **Links:** [Repo](https://github.com/meta-pytorch/opacus)
- **Discussion:** [1](https://stackoverflow.com/questions/73502727) · [2](https://stackoverflow.com/questions/79573774)
- **Popularity:** 1,975 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=24919097)

### OpenFL

**library** · by Linux Foundation / Intel-origin community · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** An open framework for federated learning aimed at healthcare and enterprise collaborations, with secure aggregation and trusted-execution options.
- **Good at:** Cross-institution workflows with a defined plan and workspace.
- **Weak at:** Smaller community than Flower.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/securefederatedai/openfederatedlearning)
- **Popularity:** 845 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It increases privacy by allowing collaborative model training or validation across local private datasets without ever sharing that data with a central server.” [source](https://github.com/securefederatedai/openfederatedlearning)

### TensorFlow Federated

**library** · by Google (now google-parfait) · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** A framework for machine learning and computations on decentralised data with a federated core language and simulation runtime.
- **Good at:** Research simulations and algorithm prototyping in TensorFlow.
- **Weak at:** TensorFlow-only; more simulation than production deployment.
- **What people say:** Users ask how to federate custom Keras models with tff.learning.from_keras_model, especially models with several inputs and DenseFeature layers. Other questions cover loading Fashion-MNIST or EMNIST client data and controlling the level of non-IID heterogeneity.
- **Links:** [Repo](https://github.com/google-parfait/tensorflow-federated)
- **Discussion:** [1](https://stackoverflow.com/questions/55434004) · [2](https://stackoverflow.com/questions/61458419) · [3](https://stackoverflow.com/questions/64760396) · [4](https://stackoverflow.com/questions/64970504)
- **Popularity:** 2,453 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=30699361)

### Unsloth (on-device-class LoRA training)

**library** · by Unsloth AI · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 · released 2023-11 · active

- **What it does:** Local training and run UI and library that lets consumer GPUs fine-tune small LMs with low memory; the common choice for personal-machine tuning.
- **Good at:** Low-VRAM LoRA/QLoRA fine-tuning on a single consumer GPU.
- **Weak at:** Single-machine training; not federated.
- **What people say:** Users ask how to load Unsloth-trained 4-bit or PEFT models with other libraries, and how to save and load models with resized token embeddings. Several threads report attribute errors after loading, and others report that GGUF export cannot find llama.cpp.
- **Links:** [Repo](https://github.com/unslothai/unsloth)
- **Discussion:** [1](https://stackoverflow.com/questions/78634439) · [2](https://stackoverflow.com/questions/78763914) · [3](https://stackoverflow.com/questions/79633111) · [4](https://stackoverflow.com/questions/79630930)
- **Popularity:** 80,694 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50736824) · [2](https://news.ycombinator.com/item?id=50724576)

### FedScale

**library** · by SymbioticLab (U. Michigan) · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021 · stale

- **What it does:** A scalable FL platform and benchmark with realistic datasets and device heterogeneity traces. Last push Dec 2023.
- **Good at:** Realistic cross-device simulation.
- **Weak at:** Not updated since 2023.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/SymbioticLab/FedScale)
- **Popularity:** 421 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FedScale is a scalable and extensible open-source federated learning (FL) engine and benchmark.” “FedScale (fedscale.ai) provides high-level APIs to implement FL algorithms, deploy and evaluate them at scale across diverse hardware and software backends.” [source](https://github.com/SymbioticLab/FedScale)

### MeZO (memory-efficient zeroth-order fine-tuning)

**library** · by Princeton NLP · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-05 · stale

- **What it does:** Fine-tunes language models using only forward passes (zeroth-order optimisation), so memory equals inference memory. Last push Jan 2024.
- **Good at:** A research route to fine-tuning large models on small memory budgets.
- **Weak at:** Convergence is slow and finicky; users struggle to reproduce results.
- **What people say:** Users report that running the example OPT-13B scripts did not converge and ask for versions and GPU details, and another thread is about non-convergence on a custom dataset.
- **Links:** [Repo](https://github.com/princeton-nlp/MeZO)
- **Discussion:** [1](https://github.com/princeton-nlp/MeZO/issues/16)
- **Popularity:** 1,185 GitHub stars · licence on record: MIT

### tiny-training (On-Device Training Under 256KB Memory)

**library** · by MIT HAN Lab · needs about 0 MB of memory (estimate) · runs on mcu · licence: MIT · released 2022 · stale

- **What it does:** A system that does sparse back-propagation and compiles the training graph ahead of time to train a model on a microcontroller within 256 KB of memory. Last push Mar 2024.
- **Good at:** Showing how training can run on MCUs with compile-time graph pruning.
- **Weak at:** Research code; users ask where training of a quantized model on custom data lives.
- **What people say:** An NXP engineer asked where to train a quantized model on a custom dataset since the repo only contains the model zoo and IR generation.
- **Links:** [Repo](https://github.com/mit-han-lab/tiny-training)
- **Discussion:** [1](https://github.com/mit-han-lab/tiny-training/issues/6)
- **Popularity:** 530 GitHub stars · licence on record: MIT

## Where to watch

- flwrlabs/flower and Flower Summit
- NVIDIA/NVFlare
- mit-han-lab TinyML papers
- ml-explore/mlx-lm
- r/MachineLearning and r/LocalLLaMA
