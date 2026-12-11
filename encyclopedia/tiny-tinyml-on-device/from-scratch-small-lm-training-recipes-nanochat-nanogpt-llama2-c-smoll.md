# From-scratch small LM training recipes (nanochat, nanoGPT, llama2.c, SmolLM recipes)

*Family: [Tiny, TinyML & on-device](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Provides end-to-end code, data mixtures and hyperparameters so you can pretrain (and chat-tune) your own small language model rather than downloading someone else's.

**Uses:** learning how LLMs work end to end; domain-specific tiny models trained on private text; researching optimizers and architectures on a 124M-class model; microcontroller or CPU-only inference of tiny models

## State of play

Karpathy's nanoGPT (2023) is still the reference teaching repo, but nanochat (Oct 2025) replaced it as the full pipeline: tokenizer, pretraining, chat tuning, eval and a web UI, with one depth knob that sets the model size. The speedrun culture around modded-nanogpt and nanochat has cut time-to-GPT-2-quality from hours to well under two on one eight-GPU node, using Muon, FP8 and better data, and an 'autoresearch' project lets coding agents tune nanochat unattended. For the sub-4B end, Hugging Face's SmolLM3 and Meta's MobileLLM publish data mixes, configs and design lessons; TinyLlama is archived. Training on a single consumer card is possible but slow (days to weeks for a GPT-2-class model) and small-GPU support in nanochat is community-patched rather than first class. Outputs of the cheap $100-class runs are fun and educational rather than useful assistants.

## What's still missing

Almost all recipes still assume rented 8-GPU nodes; a first-class recipe tuned for a single 16-24 GB consumer card (with honest quality expectations) is mostly community forks and PRs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [autoresearch](#autoresearch) | tool-app | 16 GB | ≤16 GB | nvidia | no licence file shown (check repo) | maintained |
| [LitGPT](#litgpt) | library | 8 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | active |
| [MobileLLM (training code and R1 recipes)](#mobilellm-training-code-and-r1-recipes) | library | 0.6 GB | ≤16 GB | cpu, phone, nvidia, apple | code licence not detected; weights on Hugging Face under a custom licence (check card) | active |
| [modded-nanogpt (NanoGPT speedrun)](#modded-nanogpt-nanogpt-speedrun) | library | ? | ? | nvidia | MIT | active |
| [nanochat](#nanochat) | library | 16 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [nanochat d32 weights (karpathy/nanochat-d32)](#nanochat-d32-weights-karpathynanochat-d32) | neural-model | 8.7 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [nanoGPT](#nanogpt) | library | 8 GB | ≤16 GB | nvidia, apple, cpu | MIT | maintained |
| [nanotron](#nanotron) | library | ? | ? | nvidia | Apache-2.0 | maintained |
| [SmolLM3 training recipe (SmolLM family)](#smollm3-training-recipe-smollm-family) | neural-model | 2.2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | active |
| [llama2.c](#llama2c) | library | 0.1 GB | ≤16 GB | cpu, mcu, browser | MIT | stale |
| [llm.c](#llmc) | library | ? | ? | nvidia, cpu | MIT | stale |
| [TinyLlama](#tinyllama) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 | superseded |

## Entries

### autoresearch

**tool-app** · by Andrej Karpathy · needs about 16 GB of memory (estimate) · runs on nvidia · licence: no licence file shown (check repo) · released 2026-03 · maintained

- **What it does:** Lets AI coding agents run and iterate on small single-GPU nanochat training experiments automatically, keeping changes that improve validation loss.
- **Good at:** Unattended hyperparameter and recipe tweaking on a short fixed training budget.
- **Weak at:** Gains so far are mostly hyperparameter-style changes; needs an agent API or local agent to drive it.
- **What people say:** Hacker News commenters questioned whether the LLM does better than ordinary hyperparameter search, and noted a truncated chart axis made the gains look bigger than they were.
- **Links:** [Repo](https://github.com/karpathy/autoresearch)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47291123)
- **Popularity:** 100,971 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50737771) · [2](https://github.com/karpathy/autoresearch/issues/57)

### LitGPT

**library** · by Lightning AI · n/a (20+ architectures) params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2023-03 · active

- **What it does:** From-scratch GPT implementations with ready recipes to pretrain, fine-tune and deploy many open architectures, including small TinyLlama-size and Pythia-size configs.
- **Good at:** Pretraining a 100M-1B model on one GPU with a clean CLI and FSDP when needed.
- **Weak at:** Less of a single opinionated recipe than nanochat.
- **What people say:** One hobbyist reports using LitGPT to pretrain small models at home on consumer GPUs and calls it pretty awesome. Another says QLoRA with FSDP did not work in an earlier version and finds a later fix useful.
- **Links:** [Repo](https://github.com/Lightning-AI/litgpt)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39638108) · [2](https://news.ycombinator.com/item?id=39638127)
- **Popularity:** 13,771 GitHub stars · licence on record: Apache-2.0

### MobileLLM (training code and R1 recipes)

**library** · by Meta FAIR · 125M-950M params · needs about 0.6 GB of memory (estimate) · runs on cpu, phone, nvidia, apple · licence: code licence not detected; weights on Hugging Face under a custom licence (check card) · released 2024-02 · active

- **What it does:** Training code and design guidance for sub-billion models: deep-thin layouts, embedding sharing, grouped-query attention; the R1 line adds reasoning-focused recipes with released data.
- **Good at:** Reference for how to shape a sub-1B model for phone use.
- **Weak at:** Licence is not plain open-source; the reproduction cost still assumes a GPU cluster.
- **What people say:** One commenter calls its maths results impressive for such a small model, but notes that a 140M model from another paper scores higher on GSM8K. Another doubts that its modest gains over earlier models of the same size make such models good enough for the uses of larger online models.
- **Links:** [Hugging Face](https://huggingface.co/facebook/MobileLLM-R1-950M) · [Repo](https://github.com/facebookresearch/MobileLLM) · [Paper](https://arxiv.org/abs/2402.14905)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/MobileLLM-R1-950M-base](https://huggingface.co/facebook/MobileLLM-R1-950M-base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50597215) · [2](https://news.ycombinator.com/item?id=40916744)
- **Popularity:** 1,472 GitHub stars · 287 Hugging Face likes · 3,397 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://github.com/facebookresearch/MobileLLM/issues/16) · [2](https://github.com/facebookresearch/MobileLLM/issues/15) · [3](https://github.com/facebookresearch/MobileLLM/issues/2)

### modded-nanogpt (NanoGPT speedrun)

**library** · by Keller Jordan and contributors · 124M params · memory need unknown · runs on nvidia · licence: MIT · released 2024-05 · active

- **What it does:** A community leaderboard repo searching for the fastest algorithm to train a GPT-2-small-class model to a fixed validation loss on 8 H100s, collecting techniques like the Muon optimizer, ReLU-squared, QK-norm and FP8 matmuls.
- **Good at:** A tested menu of small-model training tricks that feed back into nanochat.
- **Weak at:** Reproducing the record needs 8 H100s; the techniques transfer to smaller rigs but the tuned settings do not.
- **Research note (no link, unverified):** Referenced across nanochat discussions as the source of the optimizer and architecture changes.
- **Links:** [Repo](https://github.com/KellerJordan/modded-nanogpt)
- **Popularity:** 6,078 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50649633) · [2](https://github.com/KellerJordan/modded-nanogpt/issues/29)

### nanochat

**library** · by Andrej Karpathy · set by --depth (d12 for quick tests; d20-d26 for the headline runs) params · needs about 16 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2025-10 · active

- **What it does:** A minimal full-stack ChatGPT-style pipeline in one repo: tokenizer, pretraining, mid-training, SFT, optional RL, eval and a chat UI. A single depth setting derives the other hyperparameters.
- **Good at:** Reading and hacking a complete LLM training stack; the reference GPT-2-class run is cheap on rented 8-GPU nodes.
- **Weak at:** Single consumer GPUs need smaller device batch sizes and days to weeks; the CPU/MPS path trains only a heavily shrunken toy model and the README warns results are weak.
- **What people say:** Users report a single RTX 5070 Ti run took about 13 days, and others suggest a rented 5090 for 10-30 hours at a smaller depth. Issues show people running it on dual 5090s and 4090s with hand-edited batch settings, a community PR for single 16 GB GPUs, and output quality described as modest but fun.
- **Links:** [Hugging Face](https://huggingface.co/karpathy/nanochat-d32) · [Repo](https://github.com/karpathy/nanochat)
- **Discussion:** [1](https://github.com/karpathy/nanochat/discussions/1) · [2](https://github.com/karpathy/nanochat/issues/157) · [3](https://github.com/karpathy/nanochat/issues/45) · [4](https://news.ycombinator.com/item?id=45569350)
- **Popularity:** 61,053 GitHub stars · 98 Hugging Face likes · 1,423 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50443467) · [2](https://news.ycombinator.com/item?id=50391558) · [3](https://news.ycombinator.com/item?id=50224546) · [4](https://github.com/karpathy/nanochat/pull/145)

### nanochat d32 weights (karpathy/nanochat-d32)

**neural-model** · by Andrej Karpathy · d32 (depth-32 nanochat; size on card) params · needs about 8.7 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2025-10 · maintained

- **What it does:** Released checkpoint from the nanochat pipeline, with community ONNX conversions for browser/CPU use. Mostly an educational artefact.
- **Good at:** Seeing what a few-hundred-dollar from-scratch run produces; loading in transformers-style tooling via community ports.
- **Weak at:** Not competitive with ordinary downloaded small instruct models for real tasks.
- **What people say:** On the announcement thread commenters questioned whether the chatbot is worth the cost given modest quality while others praised it as a teaching tool.
- **Links:** [Hugging Face](https://huggingface.co/karpathy/nanochat-d32)
- **Discussion:** [1](https://github.com/karpathy/nanochat/discussions/1)
- **Popularity:** 98 Hugging Face likes · 1,423 recent downloads · licence on record: mit

### nanoGPT

**library** · by Andrej Karpathy · 124M-1.5B (GPT-2 configs) params · needs about 8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2023-01 · maintained

- **What it does:** About 300 lines of PyTorch to train or fine-tune GPT-2-sized models; the teaching repo that spawned build-nanogpt, llm.c and nanochat. Last code push Nov 2025.
- **Good at:** Understanding transformer pretraining; character-level or small-domain models on a laptop or one GPU.
- **Weak at:** No chat tuning, tokenizer training or eval; superseded for end-to-end work by nanochat.
- **What people say:** Long-running issue threads cover Apple MPS training, NaN losses after thousands of steps and whether a given loss curve is normal; the community treats it as the starting point and moves to other repos for scale.
- **Links:** [Repo](https://github.com/karpathy/nanoGPT)
- **Discussion:** [1](https://github.com/karpathy/nanoGPT/issues/28)
- **Popularity:** 65,293 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/karpathy/nanoGPT/issues/167)

### nanotron

**library** · by Hugging Face · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-02 · maintained

- **What it does:** A minimalist 3D-parallel (data/tensor/pipeline) pretraining library used for the SmolLM runs.
- **Good at:** Multi-node pretraining of small-to-mid models with readable code.
- **Weak at:** Multi-GPU focus; overkill for one card.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/huggingface/nanotron)
- **Popularity:** 2,876 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Nanotron is a library for pretraining transformer models.” [source](https://github.com/huggingface/nanotron)

### SmolLM3 training recipe (SmolLM family)

**neural-model** · by Hugging Face · 3B (also 135M-1.7B in SmolLM2) params · needs about 2.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** A fully open 3B model with published data mixtures, three-stage pretraining config and the nanotron training setup, plus dual-mode (think/no-think) instruct tuning and long context.
- **Good at:** The most complete open recipe for a sub-4B model, including the engineering blueprint.
- **Weak at:** Reproducing it is expensive (a commenter estimated about a million dollars of GPU time); the recipe is for reading more than rerunning.
- **What people say:** Hacker News called it a notable addition to the small club of truly open models with data, code and recipes, with one user already building fine-tunes on SmolLM bases.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolLM3-3B) · [Repo](https://github.com/huggingface/smollm) · [Home](https://huggingface.co/blog/smollm3)
- **Family** (as declared on Hugging Face): fine-tuned from [HuggingFaceTB/SmolLM3-3B-Base](https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44501413)
- **Popularity:** 3,970 GitHub stars · 1,086 Hugging Face likes · 142,179 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/huggingface/smollm/issues/34) · [2](https://github.com/huggingface/smollm/issues/109) · [3](https://github.com/huggingface/smollm/issues/108) · [4](https://github.com/huggingface/smollm/issues/5)

### llama2.c

**library** · by Andrej Karpathy · 15M-110M (TinyStories) up to Llama 2 7B for inference params · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, browser · licence: MIT · released 2023-07 · stale

- **What it does:** Trains small Llama-architecture models in PyTorch and runs them from a single C file of inference code. Last push Aug 2024, but countless ports exist (Java, Scala, WASM, retro hardware).
- **Good at:** The smallest possible readable inference path; training tiny narrow-domain models from scratch on a single GPU.
- **Weak at:** Not maintained; small fp32 models produce odd text outside their training format.
- **What people say:** Issue threads cover quantization experiments (comparing int8 and ggml-style q4_0 kernels) and puzzling output when a model trained on a rigid answer format is prompted free-form.
- **Links:** [Repo](https://github.com/karpathy/llama2.c)
- **Discussion:** [1](https://github.com/karpathy/llama2.c/issues/277) · [2](https://github.com/karpathy/llama2.c/issues/204)
- **Popularity:** 20,504 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48249257) · [2](https://news.ycombinator.com/item?id=47724830) · [3](https://news.ycombinator.com/item?id=47274859) · [4](https://github.com/karpathy/llama2.c/pull/298)

### llm.c

**library** · by Andrej Karpathy · 124M-1.6B (GPT-2 family) params · memory need unknown · runs on nvidia, cpu · licence: MIT · released 2024-04 · stale

- **What it does:** GPT-2 pretraining in plain C/CUDA with no PyTorch dependency. Last push June 2025.
- **Good at:** Understanding the training loop at the kernel level; its PyTorch trainer fed modded-nanogpt.
- **Weak at:** Not a general framework; inactive since nanochat took over.
- **Research note (no link, unverified):** Referenced mainly via the GPT-2 replication discussion cited by the speedrun repo.
- **Links:** [Repo](https://github.com/karpathy/llm.c)
- **Popularity:** 31,605 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/karpathy/llm.c/issues/19) · [2](https://github.com/karpathy/llm.c/issues/114) · [3](https://github.com/karpathy/llm.c/pull/236) · [4](https://github.com/karpathy/llm.c/pull/134)

### TinyLlama

**neural-model** · by TinyLlama project (SUTD) · 1.1B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 · released 2023-12 · superseded

- **What it does:** An open 1.1B Llama-architecture model pretrained on about 3T tokens to show small models can be trained far past the usual token budget. Repo archived May 2024.
- **Good at:** Still a common lightweight demo and speculative-decoding draft model.
- **Weak at:** Outclassed by newer 1B bases (Qwen3, Gemma 3, Llama 3.2).
- **Research note (no link, unverified):** Over a million downloads for the chat checkpoint, mostly as a demo model.
- **Links:** [Hugging Face](https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0) · [Repo](https://github.com/jzhang38/TinyLlama)
- **Popularity:** 8,999 GitHub stars · 1,912 Hugging Face likes · 922,320 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48597608) · [2](https://github.com/jzhang38/TinyLlama/issues/24) · [3](https://github.com/jzhang38/TinyLlama/issues/48)

## Where to watch

- karpathy on GitHub (nanochat discussions)
- KellerJordan/modded-nanogpt records
- Hugging Face smol-training blog posts
- r/LocalLLaMA
- Hacker News Show HN small-model posts
