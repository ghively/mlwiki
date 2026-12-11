# Distributed and memory-efficient training (DeepSpeed, FSDP, Accelerate, Liger Kernel, FlashAttention, bitsandbytes)

*Family: [Neural networks and graph learning](README.md) · 18 entries · maturity: mature · researched 2026-12-10*

Libraries and techniques that let a model be trained or fine-tuned on hardware with less memory or across several GPUs by sharding state, recomputing activations, lowering precision or fusing kernels.

**Uses:** Fine-tuning a 7-8B parameter model on a single 24 GB GPU by combining 4-bit or 8-bit weights, gradient checkpointing and an 8-bit optimiser; Sharding optimiser states, gradients and parameters across two or more local GPUs with DeepSpeed ZeRO or PyTorch FSDP; Offloading optimiser state to CPU RAM when GPU memory is the limit, at the cost of speed; Cutting peak memory of large-vocabulary loss and normalisation layers with fused Triton kernels such as Liger Kernel; Speeding up attention and reducing its memory use in long-context training with FlashAttention or xFormers; Writing a single training script that runs on one GPU, several GPUs or a CPU with Hugging Face Accelerate

## State of play

Most local training on consumer hardware now relies on a small set of mature tools. Hugging Face Accelerate and PyTorch FSDP handle device placement and sharding in the standard PyTorch stack, while DeepSpeed adds ZeRO sharding and CPU or NVMe offload with its own config files. Fused attention and kernel libraries (FlashAttention, xFormers, Liger Kernel) reduce memory and time per step without changing the model. Memory-saving optimisers and low-precision state (bitsandbytes 8-bit optimisers, GaLore, APOLLO, Muon) are used alongside these, and their trade-offs are still being measured in the research literature. Recent work has concentrated on FP8 and FlashAttention-3-class kernels for Hopper-class data-centre GPUs, which most single-machine users do not have. Multi-node frameworks such as Megatron-Core and Colossal-AI are designed for clusters and bring more setup than a single workstation needs.

## What's still missing

Many of the fastest kernels target specific GPU generations, so the same recipe can behave differently on consumer cards, AMD GPUs or Apple silicon. Several optimisers and some Muon and APOLLO implementations carry non-commercial or unclear licences, so check each licence before using it in a product. Offload and sharding trade memory for wall-clock time, and that trade is rarely documented for small single-GPU setups. Fully local training of models above about 13 billion parameters usually needs quantised base weights plus adapters, not full fine-tuning.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [8-bit optimisers (Adam, AdamW and momentum with block-wise quantised state)](#8-bit-optimisers-adam-adamw-and-momentum-with-block-wise-quantised-state) | classical-method | ? | ? | nvidia, cpu | n/a (published technique; implementations under their own licences) | maintained |
| [APOLLO (apollo-torch)](#apollo-apollo-torch) | library | ? | ? | nvidia, cpu | CC-BY-NC (non-commercial) | maintained |
| [bitsandbytes](#bitsandbytes) | library | ? | ? | nvidia, apple | MIT | active |
| [Colossal-AI](#colossal-ai) | library | ? | ? | nvidia | Apache-2.0 | maintained |
| [DeepSpeed](#deepspeed) | library | ? | ? | nvidia, amd, cpu | Apache-2.0 | active |
| [FlashAttention-2 (flash-attn package)](#flashattention-2-flash-attn-package) | library | ? | ? | nvidia | BSD (see LICENSE in repository) | active |
| [FlashAttention-3](#flashattention-3) | library | ? | ? | nvidia | BSD License | active |
| [Gradient checkpointing (activation recomputation)](#gradient-checkpointing-activation-recomputation) | classical-method | ? | ? | cpu, nvidia, amd, apple | n/a (published technique) | active |
| [Hugging Face Accelerate](#hugging-face-accelerate) | library | ? | ? | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Liger Kernel](#liger-kernel) | library | ? | ? | nvidia | BSD-2-Clause | active |
| [Megatron-Core (Megatron-LM)](#megatron-core-megatron-lm) | library | ? | ? | nvidia | Apache-2.0 (PyPI metadata also lists BSD; check the repository LICENSE) | active |
| [Mixed-precision training (fp16, bf16 and fp8 variants)](#mixed-precision-training-fp16-bf16-and-fp8-variants) | classical-method | ? | ? | nvidia, amd, apple, cpu | n/a (published technique) | active |
| [Muon optimiser](#muon-optimiser) | library | ? | ? | nvidia | unknown (check the reference implementation) | active |
| [PyTorch FSDP (Fully Sharded Data Parallel, FSDP2 fully_shard)](#pytorch-fsdp-fully-sharded-data-parallel-fsdp2-fully_shard) | library | ? | ? | nvidia, amd | BSD-3-Clause | active |
| [torchao](#torchao) | library | ? | ? | nvidia, cpu | BSD-3-Clause | active |
| [TorchTitan](#torchtitan) | library | ? | ? | nvidia | BSD-3-Clause | active |
| [xFormers](#xformers) | library | ? | ? | nvidia, amd | BSD-3-Clause | active |
| [GaLore (galore-torch)](#galore-galore-torch) | library | ? | ? | nvidia, cpu | Apache-2.0 | stale |

## Entries

### 8-bit optimisers (Adam, AdamW and momentum with block-wise quantised state)

**classical-method** · by community (introduced by Dettmers et al.) · memory need unknown · runs on nvidia, cpu · licence: n/a (published technique; implementations under their own licences) · released 2021-10 · maintained

- **What it does:** Optimisers that store their moment estimates in 8-bit blocks, cutting optimiser memory while keeping update rules close to the 32-bit versions.
- **Good at:** Reducing optimiser memory by a large share when fine-tuning on one GPU.
- **Weak at:** Works best with GPU kernels; the quantised state can behave differently on small models or unusual learning rates.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2110.02861) · [Home](https://huggingface.co/docs/bitsandbytes)

### APOLLO (apollo-torch)

**library** · by academic authors (Zhu et al.) · memory need unknown · runs on nvidia, cpu · licence: CC-BY-NC (non-commercial) · released 2024-12 · maintained

- **What it does:** A memory-light optimiser that estimates scaling from low-rank random projections so that the state looks like SGD with AdamW-like updates.
- **Good at:** Low optimiser memory for pretraining and fine-tuning in research settings.
- **Weak at:** The licence bars commercial use; the code is research-grade with few releases on PyPI.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2412.05270) · [Home](https://pypi.org/project/apollo-torch/)

### bitsandbytes

**library** · by bitsandbytes-foundation (Hugging Face ecosystem) · memory need unknown · runs on nvidia, apple · licence: MIT · released 2022-08 · active

- **What it does:** Low-bit (8-bit and 4-bit) matrix multiplication and 8-bit optimiser implementations used for quantised fine-tuning.
- **Good at:** Quantised LoRA-style fine-tuning through Hugging Face integrations; 8-bit AdamW-style optimisers that halve optimiser memory.
- **Weak at:** Best support is on NVIDIA CUDA; other backends are partial and change between versions.
- **What people say:** Users report an ImportError asking for Accelerate when loading a model with 8-bit quantisation, even after installing both packages and restarting the kernel. Another reports CUDA out-of-memory errors that appear only when evaluation runs during Trainer fine-tuning, while training alone works.
- **Links:** [Repo](https://github.com/bitsandbytes-foundation/bitsandbytes) · [Paper](https://arxiv.org/abs/2110.02861) · [Home](https://huggingface.co/docs/bitsandbytes)
- **Discussion:** [1](https://stackoverflow.com/questions/76924239) · [2](https://stackoverflow.com/questions/76921201)
- **Popularity:** 8,563 GitHub stars · licence on record: MIT

### Colossal-AI

**library** · by HPC-AI Tech · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2023-01 · maintained

- **What it does:** A large-model training system that combines data, tensor and pipeline parallelism with sharding and offload strategies.
- **Good at:** Offering many parallelism options in one package for experiments on several GPUs.
- **Weak at:** Designed mainly for clusters; on one machine the benefit over simpler tools is limited, and the API has changed across versions.
- **What people say:** One 2023 commenter recommends Colossal-AI's Apache-licensed RLHF pipeline and says a write-up on it suggests better quality and lower cost than an Alpaca baseline.
- **Links:** [Repo](https://github.com/hpcaitech/ColossalAI) · [Paper](https://arxiv.org/abs/2110.14883) · [Home](https://www.colossalai.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35447004) · [2](https://news.ycombinator.com/item?id=35392191)

### DeepSpeed

**library** · by Microsoft · memory need unknown · runs on nvidia, amd, cpu · licence: Apache-2.0 · released 2020-10 · active

- **What it does:** A training library whose ZeRO stages shard optimiser state, gradients and parameters across devices, with optional CPU and NVMe offload.
- **Good at:** Fitting larger models or batches on a fixed number of GPUs through configuration files; offload for memory-limited machines.
- **Weak at:** Setup is heavier than Accelerate alone, and offload makes training slower; configuration errors are common for new users.
- **What people say:** One commenter reports that the DeepSpeed package on PyPI is source-only, so installs often mean compiling from source.
- **Links:** [Repo](https://github.com/deepspeedai/DeepSpeed) · [Paper](https://arxiv.org/abs/1910.02054) · [Home](https://www.deepspeed.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47948951)

### FlashAttention-2 (flash-attn package)

**library** · by Dao-AILab (Tri Dao and collaborators) · memory need unknown · runs on nvidia · licence: BSD (see LICENSE in repository) · released 2023-07 · active

- **What it does:** An exact attention kernel that avoids materialising the full attention matrix in GPU memory, so memory grows linearly with sequence length.
- **Good at:** Long-context training and inference with lower memory; a drop-in replacement in many Hugging Face models.
- **Weak at:** Needs compiled CUDA extensions, which are slow to build; support depends on GPU generation and driver stack.
- **What people say:** Commenters say FlashAttention-2 is now superseded. One says it has not been widely used for about two years, and another notes that newer FlashAttention versions exist, so comparisons against it look dated.
- **Links:** [Repo](https://github.com/Dao-AILab/flash-attention) · [Paper](https://arxiv.org/abs/2307.08691) · [Home](https://pypi.org/project/flash-attn/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48557677) · [2](https://news.ycombinator.com/item?id=48560996)

### FlashAttention-3

**library** · by Dao-AILab and collaborators · memory need unknown · runs on nvidia · licence: BSD License · released 2024-07 · active

- **What it does:** A newer attention kernel that uses asynchrony and low-precision support aimed at Hopper-class NVIDIA GPUs.
- **Good at:** Faster attention on Hopper-class GPUs as described in the paper.
- **Weak at:** Targets data-centre GPUs; most consumer and older cards are not the intended target, and licence terms need checking.
- **What people say:** Commenters report that FlashAttention-3 gives little or no gain over FlashAttention-2 on Ampere GPUs but is faster on Hopper, where one quotes it as faster than FlashAttention-2. Another notes FlexAttention reaches a large share of its speed on Hopper, and one says a joint blog post brought it to PyTorch.
- **Links:** [Paper](https://arxiv.org/abs/2407.08608) · [Home](https://pypi.org/project/flash-attn/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41194485) · [2](https://news.ycombinator.com/item?id=41194303) · [3](https://news.ycombinator.com/item?id=41134279)

### Gradient checkpointing (activation recomputation)

**classical-method** · by community (Chen et al., 2016) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: n/a (published technique) · released 2016-04 · active

- **What it does:** Storing only some activations during the forward pass and recomputing the rest during the backward pass, trading compute for memory.
- **Good at:** Fitting deeper models or longer sequences into the same memory, available in every major framework.
- **Weak at:** Adds roughly one extra forward pass of compute per step.
- **What people say:** Practitioners report that gradient checkpointing made large fine-tunes fit in memory. One author says it kept peak memory very low while fine-tuning on an 8 GB laptop, another says it enabled full fine-tuning of 34B models on multi-GPU servers, and a third used it with other tricks to fine-tune SDXL on a free Colab GPU. One author used it to fix register spills in a GPU kernel.
- **Links:** [Paper](https://arxiv.org/abs/1604.06174) · [Home](https://huggingface.co/docs/transformers/main/en/perf_train_gpu_one)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44628138) · [2](https://news.ycombinator.com/item?id=42537182) · [3](https://news.ycombinator.com/item?id=37063828) · [4](https://news.ycombinator.com/item?id=49730249)

### Hugging Face Accelerate

**library** · by Hugging Face · memory need unknown · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2020-10 · active

- **What it does:** A thin wrapper that runs an ordinary PyTorch loop on one device, several GPUs, DeepSpeed or FSDP with a few lines of change.
- **Good at:** Moving a script between a laptop CPU, one GPU and multi-GPU setups without rewriting the training loop.
- **Weak at:** It does not add memory savings on its own; those come from the backends it wraps.
- **What people say:** One commenter reports their team found Accelerate very good and easy to use, with simple code they can adapt as needed.
- **Links:** [Repo](https://github.com/huggingface/accelerate) · [Home](https://huggingface.co/docs/accelerate)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35755211)
- **Popularity:** 9,964 GitHub stars · licence on record: Apache-2.0

### Liger Kernel

**library** · by LinkedIn · memory need unknown · runs on nvidia · licence: BSD-2-Clause · released 2024-08 · active

- **What it does:** A set of Triton kernels for common LLM layers and losses that fuse operations to cut peak memory and step time.
- **Good at:** Drop-in patches for popular Hugging Face architectures that reduce memory of large-vocabulary losses during fine-tuning.
- **Weak at:** Depends on Triton and recent NVIDIA GPUs; coverage is per model family, so unsupported architectures get no benefit.
- **What people say:** One commenter says Liger Kernel support was merged into Axolotl with an example config, which made it easy to try. Another suggests that anyone writing a custom training loop should use a third-party kernel such as Liger for fused losses.
- **Links:** [Repo](https://github.com/linkedin/Liger-Kernel) · [Paper](https://arxiv.org/abs/2410.10989) · [Home](https://pypi.org/project/liger-kernel/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41333693) · [2](https://news.ycombinator.com/item?id=47693224)

### Megatron-Core (Megatron-LM)

**library** · by NVIDIA · memory need unknown · runs on nvidia · licence: Apache-2.0 (PyPI metadata also lists BSD; check the repository LICENSE) · released 2019-09 · active

- **What it does:** NVIDIA's library of tensor, pipeline, sequence and expert parallel building blocks for transformer pretraining.
- **Good at:** Large-scale pretraining on NVIDIA clusters with mature parallelism; single-node runs are possible for smaller models and for testing.
- **Weak at:** Built for multi-GPU and multi-node clusters, so most of its benefit is lost on one workstation; setup is involved.
- **What people say:** One commenter says NVIDIA's Megatron code and papers have been open and foundational for tensor and sequence parallelism.
- **Links:** [Repo](https://github.com/NVIDIA/Megatron-LM) · [Paper](https://arxiv.org/abs/1909.08053) · [Home](https://docs.nvidia.com/megatron-core/developer-guide/latest/index.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50620082)

### Mixed-precision training (fp16, bf16 and fp8 variants)

**classical-method** · by community (Micikevicius et al., 2017) · memory need unknown · runs on nvidia, amd, apple, cpu · licence: n/a (published technique) · released 2017-10 · active

- **What it does:** Running most matrix operations in 16-bit or 8-bit floats while keeping a 32-bit master copy of the weights for stable updates.
- **Good at:** Roughly halving activation memory and speeding up matrix math on hardware with tensor cores or equivalent units.
- **Weak at:** Needs loss scaling for fp16 and careful handling for fp8; numerics differ across hardware.
- **What people say:** One commenter argues that much published fine-tuning code skips the fp32 master copy of weights, so only the smallest weights effectively update. Another says mixed precision is one of several sources of run-to-run and hardware differences that make training hard to reproduce.
- **Links:** [Paper](https://arxiv.org/abs/1710.03740) · [Home](https://huggingface.co/docs/transformers/main/en/perf_train_gpu_one)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50373986) · [2](https://news.ycombinator.com/item?id=43126738)

### Muon optimiser

**library** · by community (Keller Jordan and collaborators) · memory need unknown · runs on nvidia · licence: unknown (check the reference implementation) · released 2025-02 · active

- **What it does:** An optimiser for matrix-shaped weights that orthogonalises the momentum with a Newton-Schulz iteration before each update.
- **Good at:** Described in the paper as a scalable way to train LLM matrix weights, often used in place of AdamW for those weights.
- **Weak at:** Usually applied to hidden matrices only, with AdamW still used for embeddings and norms; the extra orthogonalisation adds cost and memory, as NVIDIA's Megatron write-up notes.
- **What people say:** One commenter, who had read only the first section of a paper, finds its claimed training-time gains for the Muon optimiser impressive.
- **Links:** [Paper](https://arxiv.org/abs/2502.16982) · [Home](https://kellerjordan.github.io/posts/muon/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48498123)

### PyTorch FSDP (Fully Sharded Data Parallel, FSDP2 fully_shard)

**library** · by PyTorch (Meta) · memory need unknown · runs on nvidia, amd · licence: BSD-3-Clause · released 2022 · active

- **What it does:** PyTorch's built-in sharding of parameters, gradients and optimiser state across data-parallel ranks, with the fully_shard API in newer releases.
- **Good at:** Staying inside the core PyTorch stack with no extra framework; works with torch.compile and mixed precision settings.
- **Weak at:** Requires understanding of sharding strategies to tune; checkpoint formats differ between versions.
- **What people say:** One commenter reports writing a minimal FSDP re-implementation after finding the PyTorch codebase powerful but hard to navigate. Another describes training 7B and 13B models with FSDP on eight A100 GPUs, with cost cut through spot instances.
- **Links:** [Paper](https://arxiv.org/abs/2304.11277) · [Home](https://pytorch.org/docs/stable/distributed.fsdp.fully_shard.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46784462) · [2](https://news.ycombinator.com/item?id=35381946)

### torchao

**library** · by PyTorch · memory need unknown · runs on nvidia, cpu · licence: BSD-3-Clause · released 2023-11 · active

- **What it does:** PyTorch's architecture-optimisation package for quantisation, sparsity and low-precision training and inference.
- **Good at:** Native quantisation paths for PyTorch models without a separate runtime.
- **Weak at:** Feature coverage shifts quickly; some paths need specific GPUs or PyTorch builds.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://pypi.org/project/torchao/) · [Home](https://pytorch.org/ao)

### TorchTitan

**library** · by PyTorch (Meta) · memory need unknown · runs on nvidia · licence: BSD-3-Clause · released 2024-04 · active

- **What it does:** A reference platform for pretraining generative models with FSDP2, activation checkpointing and mixed precision built in.
- **Good at:** A readable, native-PyTorch example of the memory techniques above in one place.
- **Weak at:** Oriented to pretraining at scale; the configuration surface is large for a single-GPU user.
- **What people say:** One commenter explains that TorchTitan, like torchao and torchtune, was moved out of the core PyTorch repository so that its own development and CI are easier to manage.
- **Links:** [Repo](https://github.com/pytorch/torchtitan) · [Home](https://pypi.org/project/torchtitan/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41704323)

### xFormers

**library** · by Meta (Facebook Research) · memory need unknown · runs on nvidia, amd · licence: BSD-3-Clause · released 2021-10 · active

- **What it does:** A collection of composable transformer building blocks, including memory-efficient attention and fused layers.
- **Good at:** Swapping in efficient attention and feed-forward blocks in custom PyTorch models.
- **Weak at:** Many of its kernels are tied to specific PyTorch and CUDA versions, which can make installs fragile.
- **What people say:** Commenters report xFormers working well on recent NVIDIA cards, with one running image generation on a 5090 with xFormers and diffusers. AMD support has lagged: one calls it still pretty iffy, another says it works on a 7900-series card under ROCm, and one describes the pain of building CUDA extensions without matching wheels.
- **Links:** [Repo](https://pypi.org/project/xformers/) · [Home](https://facebookresearch.github.io/xformers/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46177259) · [2](https://news.ycombinator.com/item?id=44281211) · [3](https://news.ycombinator.com/item?id=41723493) · [4](https://news.ycombinator.com/item?id=44896418)

### GaLore (galore-torch)

**library** · by academic authors (Zhao et al.) · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-03 · stale

- **What it does:** An optimiser wrapper that projects gradients into a low-rank subspace so that the optimiser state is much smaller than in full-rank training.
- **Good at:** Full-parameter training with lower optimiser memory and no separate adapter step.
- **Weak at:** Projection updates add compute; the PyPI release is from 2024-03 and newer variants exist.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2403.03507) · [Home](https://pypi.org/project/galore-torch/)

## Where to watch

- <https://pypi.org/project/deepspeed/>
- <https://huggingface.co/docs/accelerate>
- <https://pytorch.org/docs/stable/fsdp.html>
- <https://pypi.org/project/liger-kernel/>
- <https://pypi.org/project/flash-attn/>
- <https://huggingface.co/docs/bitsandbytes>
- <https://pytorch.org/ao>
