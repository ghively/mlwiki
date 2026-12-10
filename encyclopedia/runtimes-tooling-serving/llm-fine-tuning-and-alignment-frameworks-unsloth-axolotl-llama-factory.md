# LLM fine-tuning and alignment frameworks (Unsloth, Axolotl, LLaMA-Factory, TRL, torchtune, PEFT, ms-swift)

*Family: [Runtimes, tooling & serving](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-10*

Trains or adapts an open-weight language model on new data, through supervised tuning, adapter methods such as LoRA, preference optimisation or reinforcement learning, using a library, a config-driven CLI or a web UI.

**Uses:** Train a LoRA adapter that teaches a 7B to 14B chat model a house style on one consumer GPU; Run QLoRA on a single workstation GPU and export the result to a GGUF file for a local runtime; Run a preference-optimisation or GRPO job on a multi-GPU box with a reward function written in Python; Fine-tune a small model on a Mac with the MLX stack and keep the adapter in the same runtime; Launch a fine-tune from a browser form for a team that does not want to write training scripts; Stack a memory-saving kernel library under an existing Hugging Face training loop

## State of play

Local fine-tuning now has several mature frameworks, and most of them sit on top of Hugging Face Transformers and the PEFT adapter library. Single-GPU LoRA and QLoRA runs on consumer NVIDIA cards are routine, and Unsloth, Axolotl and LLaMA-Factory each cover that case with different trade-offs between speed, configuration style and interface. Reinforcement-learning and GRPO-style training has spread from TRL into frameworks such as OpenRLHF, verl and ms-swift, but these mostly assume several GPUs and a cluster-like setup. Several projects that were prominent in 2024 have slowed down: torchtune's README now says it is no longer actively maintained, and the newest release of AutoTrain Advanced on PyPI dates from early 2025. Apple-silicon users have a separate path through MLX-LM, which fine-tunes inside unified memory rather than on CUDA.

## What's still missing

Most high-throughput paths still need NVIDIA GPUs, and AMD and Apple support varies by project and is often narrower than the headline docs suggest. Multi-GPU RL runs need a cluster-style setup that a single workstation cannot give. Some tools, such as Unsloth Studio and Kiln's fine-tune step, pair the local code with a separate licence or with hosted providers, so a local-only workflow must be checked feature by feature. Model weights carry their own licences that the framework licence does not cover.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Axolotl](#axolotl) | library | ? | ? | nvidia, amd | Apache-2.0 | active |
| [H2O LLM Studio](#h2o-llm-studio) | tool-app | ? | ? | nvidia | Apache-2.0 | maintained |
| [Kiln](#kiln) | tool-app | ? | ? | cpu | MIT (Python library); desktop app is source-available | active |
| [Liger Kernel](#liger-kernel) | library | ? | ? | nvidia | BSD-2-Clause | active |
| [LitGPT](#litgpt) | library | ? | ? | nvidia, cpu | Apache-2.0 | maintained |
| [LLaMA-Factory](#llama-factory) | tool-app | ? | ? | nvidia | Apache-2.0 | maintained |
| [MLX-LM (LoRA and fine-tuning module)](#mlx-lm-lora-and-fine-tuning-module) | library | ? | ? | apple | MIT | active |
| [ms-swift (Scalable lightWeight Infrastructure for Fine-Tuning)](#ms-swift-scalable-lightweight-infrastructure-for-fine-tuning) | library | ? | ? | nvidia | Apache-2.0 | active |
| [OpenRLHF](#openrlhf) | library | ? | ? | nvidia | Apache-2.0 | active |
| [Oumi](#oumi) | library | ? | ? | nvidia, cpu | Apache-2.0 | active |
| [PEFT (Parameter-Efficient Fine-Tuning)](#peft-parameter-efficient-fine-tuning) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [TRL (Transformer Reinforcement Learning)](#trl-transformer-reinforcement-learning) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Unsloth](#unsloth) | library | ? | ? | nvidia | Apache-2.0 (core library); Studio UI reported as AGPL-3.0 | active |
| [verl (Volcano Engine Reinforcement Learning for LLMs)](#verl-volcano-engine-reinforcement-learning-for-llms) | library | ? | ? | nvidia | Apache-2.0 | active |
| [AutoTrain Advanced](#autotrain-advanced) | tool-app | ? | ? | nvidia, cpu | Apache-2.0 | stale |
| [torchtune](#torchtune) | library | ? | ? | nvidia, cpu | BSD-3-Clause | stale |
| [XTuner](#xtuner) | library | ? | ? | nvidia | Apache-2.0 | stale |

## Entries

### Axolotl

**library** · by Axolotl AI Cloud · memory need unknown · runs on nvidia, amd · licence: Apache-2.0 · released 2024-11 · active

- **What it does:** YAML-configured fine-tuning framework that wraps Hugging Face training code and covers full fine-tuning, LoRA, QLoRA, preference tuning and GRPO from one config format.
- **Good at:** Reproducible runs described in a single config file, multi-GPU training, sample packing, and a wide menu of preference-optimisation methods.
- **Weak at:** The configuration surface is large and needs reading the docs; it expects a working CUDA or ROCm Python environment.
- **What people say:** Practitioners describe Axolotl as a good configuration-driven fine-tuning tool. One regular user reports that its FSDP support was broken while its DeepSpeed path was solid, and another says they prefer its config approach and slightly prefer it to Unsloth.
- **Links:** [Repo](https://github.com/axolotl-ai-cloud/axolotl) · [Home](https://docs.axolotl.ai/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39638548) · [2](https://news.ycombinator.com/item?id=39094184) · [3](https://news.ycombinator.com/item?id=44724887)

### H2O LLM Studio

**tool-app** · by H2O.ai · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2023-08 · maintained

- **What it does:** No-code web interface and framework for fine-tuning open LLMs with LoRA and related adapter methods, with experiment tracking in the browser.
- **Good at:** Teams that want a graphical workflow for dataset upload, hyperparameter sweeps and comparing runs without writing code.
- **Weak at:** Its release cadence is slower than the newer frameworks, and it is less used for the latest RL methods.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/h2oai/h2o-llmstudio) · [Home](https://docs.h2o.ai/h2o-llmstudio)

### Kiln

**tool-app** · by Kiln AI · memory need unknown · runs on cpu · licence: MIT (Python library); desktop app is source-available · released 2024-08 · active

- **What it does:** Desktop app and Python library for building datasets, evaluations and synthetic data for LLM tasks, with a path to fine-tune models through hosted providers.
- **Good at:** Assembling a task-specific dataset and eval set, then exporting it for a fine-tune on a local or hosted runtime.
- **Weak at:** The fine-tune launch step calls third-party hosted providers, so the local-only path is dataset and eval work; the desktop app licence is not an open-source licence.
- **What people say:** One commenter uses Kiln to build datasets for a fine-tuning task and has contributed to the repository. Another recommends it as a tool that covers synthetic data generation, fine-tuning and evals.
- **Links:** [Repo](https://github.com/Kiln-AI/Kiln) · [Home](https://kiln-ai.github.io/Kiln/kiln_core_docs/kiln_ai.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44151791) · [2](https://news.ycombinator.com/item?id=43435078)

### Liger Kernel

**library** · by LinkedIn · memory need unknown · runs on nvidia · licence: BSD-2-Clause · released 2024-08 · active

- **What it does:** Collection of Triton GPU kernels that replace common transformer layers, such as fused cross-entropy and normalisation, to lower memory use during training.
- **Good at:** Drop-in speed and memory gains for existing Hugging Face or custom training loops on NVIDIA GPUs.
- **Weak at:** It helps only the kernels it covers, so the gain depends on the model family and batch size.
- **What people say:** One commenter says Liger Kernel support was merged into Axolotl with an example config, which made it easy to try. Another suggests that anyone writing a custom training loop should use a third-party kernel such as Liger for fused losses.
- **Links:** [Repo](https://github.com/linkedin/Liger-Kernel) · [Home](https://pypi.org/project/liger-kernel/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41333693) · [2](https://news.ycombinator.com/item?id=47693224)

### LitGPT

**library** · by Lightning AI · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-02 · maintained

- **What it does:** Command-line and Python toolkit with readable implementations of many open LLM architectures, supporting pretraining, fine-tuning and inference.
- **Good at:** Inspecting and modifying model code, and running LoRA or full fine-tuning with a small set of CLI commands.
- **Weak at:** Its released model list is curated rather than broad, and the largest runs need multi-GPU hardware.
- **What people say:** One hobbyist reports using LitGPT to pretrain small models at home on consumer GPUs and calls it pretty awesome. Another says QLoRA with FSDP did not work in an earlier version and finds a later fix useful.
- **Links:** [Repo](https://github.com/Lightning-AI/litgpt) · [Home](https://pypi.org/project/litgpt/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39638108) · [2](https://news.ycombinator.com/item?id=39638127)
- **Popularity:** 13,771 GitHub stars · licence on record: Apache-2.0

### LLaMA-Factory

**tool-app** · by hiyouga (community) · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-05 · maintained

- **What it does:** Fine-tuning toolkit with a command-line interface and a browser web UI (LlamaBoard) that drives many open-weight model families through one set of training recipes.
- **Good at:** Users who prefer a point-and-click interface, wide model-family coverage, and LoRA or full-parameter runs with a single launcher.
- **Weak at:** Model weights carry their own licences that the code licence does not cover; the web UI is convenient but hides some lower-level options.
- **What people say:** One commenter reports that LLaMA-Factory also covers pre-training, reward-model training and RL, not only SFT, and says a team built a managed training service on top of it that is well supported. The same commenter notes that good results on that setup need serious hardware.
- **Links:** [Repo](https://github.com/hiyouga/LLaMA-Factory) · [Paper](https://arxiv.org/abs/2403.13372) · [Home](https://pypi.org/project/llamafactory/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45297112)

### MLX-LM (LoRA and fine-tuning module)

**library** · by Apple MLX community · memory need unknown · runs on apple · licence: MIT · released 2024-01 · active

- **What it does:** Apple-silicon library for running and fine-tuning language models with the MLX array framework, including LoRA and QLoRA training on the unified memory of a Mac.
- **Good at:** Fine-tuning a small or mid-sized model directly on a Mac and exporting the adapter for the same runtime.
- **Weak at:** It runs only on Apple silicon, and the largest models need a Mac with a large unified memory pool.
- **What people say:** One commenter argues that on a Mac the baseline to beat is MLX rather than llama.cpp, since llama.cpp is not the fast path on Apple Silicon for most models. Another reports waiting for an mlx-lm branch to add support for a newer model.
- **Links:** [Home](https://pypi.org/project/mlx-lm/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49918132) · [2](https://news.ycombinator.com/item?id=48999012)

### ms-swift (Scalable lightWeight Infrastructure for Fine-Tuning)

**library** · by ModelScope · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2023-08 · active

- **What it does:** Training and deployment framework from ModelScope covering LoRA and full fine-tuning, preference and reinforcement-learning methods, and multimodal models.
- **Good at:** Broad model-family support in one toolchain, including vision-language and speech models, with built-in deployment helpers.
- **Weak at:** Documentation is split between English and Chinese pages, and many features assume the ModelScope model hub.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/modelscope/ms-swift) · [Home](https://swift.readthedocs.io/en/latest/)
- **Popularity:** 16,217 GitHub stars · licence on record: Apache-2.0

### OpenRLHF

**library** · by OpenRLHF project · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-07 · active

- **What it does:** Ray-based framework for reinforcement learning from human feedback and verifier-based RL, placing actor, reward, reference and critic models on separate GPUs.
- **Good at:** Multi-GPU RLHF and GRPO-style runs on models that do not fit a single card, with vLLM generation during training.
- **Weak at:** It targets clusters rather than one workstation, and the Ray setup adds operational overhead.
- **What people say:** One commenter reports running OpenRLHF-based DPO training on AMD hardware with recent ROCm and PyTorch, with results that seemed to be doing fine for small runs.
- **Links:** [Repo](https://github.com/OpenRLHF/OpenRLHF) · [Paper](https://arxiv.org/abs/2405.11143) · [Home](https://openrlhf.readthedocs.io/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44280695)
- **Popularity:** 10,197 GitHub stars · licence on record: Apache-2.0

### Oumi

**library** · by Oumi AI · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-01 · active

- **What it does:** Open-source platform for training, evaluating and running open models with one configuration system that covers supervised tuning, preference tuning and evaluation.
- **Good at:** Running one pipeline from data preparation through training to evaluation under the same config format.
- **Weak at:** The platform is broad, so a narrow fine-tune can be more setup than a single-purpose trainer needs.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://oumi.ai/docs)

### PEFT (Parameter-Efficient Fine-Tuning)

**library** · by Hugging Face · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-01 · active

- **What it does:** Hugging Face library that attaches small trainable adapter modules, such as LoRA, to a frozen base model so that only a small share of weights is updated.
- **Good at:** Producing small adapter files for a base model, switching between adapters, and combining the library with quantised loading.
- **Weak at:** It does not change the base model's memory need for inference; adapter quality depends on the chosen rank and training data.
- **What people say:** Commenters report that LoRA-style PEFT fine-tuning of LLaMA-class models ran on a consumer GPU or a free Colab instance, and that 8-bit PEFT training needed little memory. One commenter finds that even with PEFT or LoRA, managing smaller open models remains annoying.
- **Links:** [Repo](https://github.com/huggingface/peft) · [Paper](https://arxiv.org/abs/2106.09685) · [Home](https://huggingface.co/docs/peft/index)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35133825) · [2](https://news.ycombinator.com/item?id=35106692) · [3](https://news.ycombinator.com/item?id=40599724)

### TRL (Transformer Reinforcement Learning)

**library** · by Hugging Face · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2020-03 · active

- **What it does:** Hugging Face library of trainers for supervised fine-tuning, preference optimisation (DPO and related methods), reward modelling and reinforcement learning with GRPO or PPO.
- **Good at:** Writing training scripts on top of Transformers and PEFT, and trying newer preference methods that the Hugging Face ecosystem implements.
- **Weak at:** Large RL runs need several GPUs and external inference servers; the API changes between releases, so pinning versions matters.
- **What people say:** One Stack Overflow question reports a TypeError because SFTTrainer does not accept a tokenizer keyword argument in the installed version.
- **Links:** [Paper](https://arxiv.org/abs/2305.18290) · [Home](https://huggingface.co/docs/trl/index)
- **Discussion:** [1](https://stackoverflow.com/questions/79546910)

### Unsloth

**library** · by Unsloth AI · memory need unknown · runs on nvidia · licence: Apache-2.0 (core library); Studio UI reported as AGPL-3.0 · released 2024-08 · active

- **What it does:** Fine-tuning library built around hand-written GPU kernels that aim to cut training memory and time for LoRA, QLoRA and reinforcement-learning runs on common open-weight models.
- **Good at:** Single-GPU LoRA and QLoRA runs on consumer NVIDIA cards, notebook-style examples, export of trained adapters to GGUF for local runtimes.
- **Weak at:** Its speed and memory gains are tied to its own kernels and supported model families; multi-node training and non-NVIDIA hardware are not its focus.
- **What people say:** Users ask how to create embeddings from a 4-bit Unsloth model with LangChain, and one reports the error "LlamaForCausalLM has no attribute max_seq_length" when loading a saved PEFT model for streaming. Other questions cover saving and loading a PEFT model with resized token embeddings, and one reports that save_pretrained_gguf does not find llama.cpp on an Azure VM.
- **Links:** [Repo](https://github.com/unslothai/unsloth) · [Paper](https://arxiv.org/abs/2305.14314) · [Home](https://unsloth.ai/docs)
- **Discussion:** [1](https://stackoverflow.com/questions/78634439) · [2](https://stackoverflow.com/questions/78763914) · [3](https://stackoverflow.com/questions/79633111) · [4](https://stackoverflow.com/questions/79630930)
- **Popularity:** 80,694 GitHub stars · licence on record: Apache-2.0

### verl (Volcano Engine Reinforcement Learning for LLMs)

**library** · by ByteDance Seed and verl project · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-11 · active

- **What it does:** Reinforcement-learning training framework for LLMs built on the HybridFlow design, with pluggable rollout engines and FSDP or Megatron training backends.
- **Good at:** Research-style RL post-training runs, including verifiable-reward tasks, on multi-GPU machines.
- **Weak at:** It is built for multi-node clusters; a single-GPU workstation can run only small examples.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/verl-project/verl) · [Paper](https://arxiv.org/abs/2409.19256) · [Home](https://verl.readthedocs.io/en/latest/)

### AutoTrain Advanced

**tool-app** · by Hugging Face · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 · released 2023-01 · stale

- **What it does:** Command-line and web tool from Hugging Face that runs fine-tuning jobs for text, image and tabular tasks with a few CLI arguments.
- **Good at:** Quick baseline fine-tunes of a Hub model on a local GPU without writing a training script.
- **Weak at:** Its latest PyPI release is from 2025-01, and the hosted AutoTrain service is a separate product outside this catalog's scope.
- **What people say:** One commenter reports training a 7B model with AutoTrain Advanced on Colab using its install-and-run setup.
- **Links:** [Repo](https://github.com/huggingface/autotrain-advanced) · [Home](https://huggingface.co/docs/autotrain/index)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38426104)

### torchtune

**library** · by Meta and PyTorch · memory need unknown · runs on nvidia, cpu · licence: BSD-3-Clause · released 2024-03 · stale

- **What it does:** Native PyTorch library of recipes for fine-tuning and post-training open-weight LLMs, with configs written as plain Python and YAML.
- **Good at:** Readable reference recipes for LoRA and full fine-tuning in pure PyTorch, and as a teaching codebase for training internals.
- **Weak at:** Its README says it is no longer actively maintained, and the latest PyPI release is from 2025-04, so it is a poor base for new projects.
- **What people say:** One commenter recommends torchtune for fine-tuning LLMs in memory-constrained setups, saying it can run on a single consumer GPU.
- **Links:** [Repo](https://github.com/meta-pytorch/torchtune) · [Paper](https://arxiv.org/abs/2605.21442) · [Home](https://pytorch.org/torchtune/main/index.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41690788)

### XTuner

**library** · by InternLM (XTuner contributors) · memory need unknown · runs on nvidia · licence: Apache-2.0 · released unknown · stale

- **What it does:** Python toolkit for fine-tuning language models and vision-language models. Supports LoRA, QLoRA and full-parameter training, and LLaVA-style multimodal training, with DeepSpeed for multi-GPU runs.
- **Good at:** Covers text-only and image-plus-text fine-tuning in one toolkit, with configs for several open model families.
- **Weak at:** The last PyPI upload is 11 July 2025 (version 0.2.0), so it may not track newer model families. The project's own examples are written for CUDA GPUs.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/xtuner/)

## Where to watch

- <https://pypi.org/project/unsloth/>
- <https://docs.axolotl.ai/>
- <https://huggingface.co/docs/trl/index>
- <https://huggingface.co/docs/peft/index>
- <https://swift.readthedocs.io/en/latest/>
- <https://openrlhf.readthedocs.io/>
- <https://verl.readthedocs.io/en/latest/>
- <https://pypi.org/project/mlx-lm/>
