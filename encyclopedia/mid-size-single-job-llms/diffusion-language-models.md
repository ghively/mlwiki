# Diffusion language models

*Family: [Mid-size single-job LLMs](README.md) · 18 entries · maturity: early · researched 2026-12-02*

Language models that generate text by iteratively denoising a block of tokens in parallel instead of predicting one token at a time, aiming for faster decoding.

**Uses:** Faster single-user generation; Code completion and infilling; Parallel drafting for speculative decoding; Research on non-autoregressive text

## State of play

2026 was the year diffusion language models got serious open releases: Google's DiffusionGemma (26B-A4B, Apache-2.0), NVIDIA's Nemotron-Labs-Diffusion (3B to 14B, one model that can run autoregressive, diffusion or self-speculative decoding), Ant's LLaDA2.x, Tencent's WeDLM and ByteDance's Stable-DiffCoder. Earlier open pioneers (LLaDA 8B, Dream 7B, Apple's DiffuCoder) are still the best documented. Most are adaptations of autoregressive models. The catch for small users: speed gains are largest at batch size one on big GPUs; a user prototype on an RTX 3060 found the autoregressive mode faster than the diffusion modes, and tooling lags (a Transformers 5 segfault on LLaDA, empty-output bugs on Stable-DiffCoder, CPU engines from small independent projects). Closed diffusion services are not catalogued.

## What's still missing

Mainline llama.cpp and Ollama support is missing or partial, so most 16 GB users must run research stacks; the best open diffusion model (DiffusionGemma) is borderline for 16 GB. There is no independent comparison showing a diffusion model beating a well-served autoregressive model at the same memory budget for single users on consumer hardware.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DiffuCoder-7B-Instruct](#diffucoder-7b-instruct) | neural-model | 5 GB | ≤16 GB | nvidia, cpu, apple | Apple AMLR model licence (read before use) | maintained |
| [DiffusionGemma 26B-A4B-it](#diffusiongemma-26b-a4b-it) | neural-model | 14 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [dLLM (library) and dllm-hub small models](#dllm-library-and-dllm-hub-small-models) | library | 1.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [dLLM inference engines (dInfer, diffuse-cpp, mojo-dllm)](#dllm-inference-engines-dinfer-diffuse-cpp-mojo-dllm) | library | <1 MB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Dream-v0-Instruct-7B (and Dream-Coder)](#dream-v0-instruct-7b-and-dream-coder) | neural-model | 5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Fast-dLLM v2 (1.5B and 7B)](#fast-dllm-v2-15b-and-7b) | neural-model | 1.5 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [FLUNG 8B](#flung-8b) | neural-model | 18 GB | 32 GB class | nvidia | CC BY-NC 4.0 (non-commercial research use) | active |
| [LFM2.5-Encoder-350M-Diffusion](#lfm25-encoder-350m-diffusion) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple, phone | LFM Open Licence 1.0 (custom) | active |
| [LLaDA-8B Core ML port (mlboydaisuke)](#llada-8b-core-ml-port-mlboydaisuke) | neural-model | 6.3 GB | ≤16 GB | apple, phone | Apache-2.0 | active |
| [LLaDA-8B-Instruct](#llada-8b-instruct) | neural-model | 5.5 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [LLaDA-MoE-7B-A1B-Instruct](#llada-moe-7b-a1b-instruct) | neural-model | 4.5 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | maintained |
| [LLaDA2.1-mini (and 2.0-mini)](#llada21-mini-and-20-mini) | neural-model | 10 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Nemotron-Labs-Diffusion (3B, 8B, 14B)](#nemotron-labs-diffusion-3b-8b-14b) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu | NVIDIA Open Model License | active |
| [SDAR (1.7B, 4B, 8B, 30B-A3B)](#sdar-17b-4b-8b-30b-a3b) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Stable-DiffCoder-8B-Instruct](#stable-diffcoder-8b-instruct) | neural-model | 5.5 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [W1-4B-dLLM-Base](#w1-4b-dllm-base) | neural-model | 9 GB | ≤16 GB | cpu, nvidia, amd, apple | not stated on card | active |
| [WeDLM-8B-Instruct](#wedlm-8b-instruct) | neural-model | 5.5 GB | ≤16 GB | nvidia | Apache-2.0 (card); GitHub lists 'other' | maintained |
| [CoDA-1.7B-Instruct](#coda-17b-instruct) | neural-model | 1.5 GB | ≤16 GB | nvidia, cpu | CC-BY-NC-4.0 (non-commercial) | stale |

## Entries

### DiffuCoder-7B-Instruct

**neural-model** · by Apple · 7B params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apple AMLR model licence (read before use) · released 2025-06 · maintained

- **What it does:** Code diffusion model (Dream-style) instruction-tuned on OpenCoder SFT data, with a coupled-GRPO RL variant; GGUF builds exist.
- **Good at:** A well-studied code-diffusion baseline.
- **Weak at:** Non-Apache licence; modest community.
- **Research note (no link, unverified):** The cpGRPO variant has hundreds of likes; threads not read.
- **Links:** [Hugging Face](https://huggingface.co/apple/DiffuCoder-7B-Instruct) · [Repo](https://github.com/apple/ml-diffucoder) · [Paper](https://arxiv.org/abs/2506.20639)
- **Family** (as declared on Hugging Face): fine-tuned from [apple/DiffuCoder-7B-Base](https://huggingface.co/apple/DiffuCoder-7B-Base)
- **Popularity:** 843 GitHub stars · 64 Hugging Face likes · 734 recent downloads · licence on record: apple-amlr
- **How it works, from the project's page** (picked by a model, not rewritten): “The DiffuCoder-7B-Instruct model builds on the DiffuCoder-7B-Base checkpoint with instruction-tuning to better follow code-related prompts.” [source](https://huggingface.co/apple/DiffuCoder-7B-Instruct)

### DiffusionGemma 26B-A4B-it

**neural-model** · by Google DeepMind · 25.2B MoE (3.8B active) params · needs about 14 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** Gemma 4 26B-A4B turned into a block-diffusion model: an autoregressive encoder caches the prompt, a bidirectional decoder denoises 256-token canvases in parallel; accepts text, images and video and outputs text; 256K context; thinking modes.
- **Good at:** Low-latency single-stream generation on one GPU, with a very large ecosystem of builds (NVFP4, FP8, MLX 4-bit, AWQ, GGUF).
- **Weak at:** Borderline for 16 GB: the Q4_K_M GGUF is 16.8 GB, so only 4-bit MLX or AWQ builds around 14 GB (estimate) fit; some users call model naming misleading about expert counts.
- **What people say:** A maintainer confirms code and weights are both Apache-2.0; a thread notes the model name's 'A4B' counts per-token experts, not the experts a canvas touches. People keep asking for GGUF and imatrix quants, and tooling issues (tokenizer, denoiser) fill community repos.
- **Links:** [Hugging Face](https://huggingface.co/google/diffusiongemma-26B-A4B-it) · [Home](https://huggingface.co/unsloth/diffusiongemma-26B-A4B-it-GGUF)
- **Discussion:** [1](https://huggingface.co/google/diffusiongemma-26B-A4B-it/discussions/22) · [2](https://huggingface.co/google/diffusiongemma-26B-A4B-it/discussions/29) · [3](https://huggingface.co/google/diffusiongemma-26B-A4B-it/discussions/31)
- **Popularity:** 1,346 Hugging Face likes · 337,443 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48517108) · [2](https://news.ycombinator.com/item?id=48480481)

### dLLM (library) and dllm-hub small models

**library** · by ZHZisZZ and community · 0.5B to 8B reference models params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** A library for training and sampling diffusion language models (MDLM, block diffusion, LLaDA and Dream support), plus small public checkpoints that convert Qwen3-0.6B and Qwen2.5-Coder-0.5B into diffusion models.
- **Good at:** Experimenting with diffusion fine-tuning and RL on a single GPU.
- **Weak at:** Research-grade; small models are weak.
- **What people say:** A large GitHub following (about 2,700 stars); its issues request LLaDA 2.1 SFT support and decoding variants.
- **Links:** [Hugging Face](https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1) · [Repo](https://github.com/ZHZisZZ/dllm) · [Paper](https://huggingface.co/papers/2602.22661)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Discussion:** [1](https://github.com/ZHZisZZ/dllm/issues/112)
- **Popularity:** 2,738 GitHub stars · 19 Hugging Face likes · 8,985 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/ZHZisZZ/dllm/pull/89) · [2](https://github.com/ZHZisZZ/dllm/pull/79) · [3](https://github.com/ZHZisZZ/dllm/pull/66)

### dLLM inference engines (dInfer, diffuse-cpp, mojo-dllm)

**library** · by inclusionAI and independent projects · needs about <1 MB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026 · active

- **What it does:** dInfer (Ant) is an efficient inference framework for diffusion LMs; diffuse-cpp runs LLaDA and Dream on CPU in GGML/GGUF with Q4_K_M; mojo-dllm runs LLaDA and Dream locally in Mojo (and is building DiffusionGemma support).
- **Good at:** Getting dLLMs running without the Transformers stack, including on CPU.
- **Weak at:** Young projects with small contributor bases; mainstream llama.cpp does not cover them.
- **What people say:** Independent maintainers actively post on model cards to announce CPU engines; mojo-dllm has issues about DiffusionGemma's tokenizer and denoiser.
- **Links:** [Repo](https://github.com/inclusionAI/dInfer) · [Home](https://github.com/iafiscal1212/diffuse-cpp)
- **Discussion:** [1](https://github.com/dllm-labs/mojo-dllm/issues/62) · [2](https://github.com/dllm-labs/mojo-dllm/issues/65)
- **Popularity:** 494 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/inclusionAI/dInfer/issues/8) · [2](https://github.com/inclusionAI/dInfer/issues/28)

### Dream-v0-Instruct-7B (and Dream-Coder)

**neural-model** · by HKU NLP (Dream team) · 7B params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Open 7B diffusion LLM initialised from an autoregressive Qwen2.5 and adapted; a code variant also exists; GGUFs via community.
- **Good at:** A well-known base for research and CPU ports.
- **Weak at:** Slow tooling; the project has had few updates since 2025.
- **What people say:** A thread on its Hub card announces diffuse-cpp with pre-quantised GGUF and gets a friendly reply from the Dream team.
- **Links:** [Hugging Face](https://huggingface.co/Dream-org/Dream-v0-Instruct-7B) · [Repo](https://github.com/DreamLM/Dream) · [Paper](https://arxiv.org/abs/2508.15487)
- **Discussion:** [1](https://huggingface.co/Dream-org/Dream-v0-Instruct-7B/discussions/4)
- **Popularity:** 1,298 GitHub stars · 165 Hugging Face likes · 39,548 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/DreamLM/Dream/issues/42) · [2](https://github.com/DreamLM/Dream/issues/36) · [3](https://github.com/DreamLM/Dream/issues/2) · [4](https://github.com/DreamLM/Dream/issues/41) · [5](https://github.com/DreamLM/Dream/issues/52)

### Fast-dLLM v2 (1.5B and 7B)

**neural-model** · by NVIDIA / MIT (Efficient-Large-Model) · 1.5B / 7B params · needs about 1.5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-12 · maintained

- **What it does:** Adapts a pretrained Qwen2.5 Instruct to a block-diffusion decoder with only about 1B tokens of fine-tuning, with block-level and sub-block caches for parallel decoding.
- **Good at:** Cheap adaptation recipe; the 1.5B is tiny.
- **Weak at:** Adaptations inherit the base model's limits; modest community use.
- **What people say:** One GitHub user reports having verified that Fast-dLLM is very effective and asks for evaluation scripts beyond GSM8K and HumanEval. Other reports cover a multi-GPU HumanEval evaluation error and a suspected token-counting mismatch in its throughput numbers.
- **Links:** [Hugging Face](https://huggingface.co/Efficient-Large-Model/Fast_dLLM_v2_7B) · [Repo](https://github.com/NVlabs/Fast-dLLM)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
- **Discussion:** [1](https://github.com/NVlabs/Fast-dLLM/issues/4) · [2](https://github.com/NVlabs/Fast-dLLM/issues/24) · [3](https://github.com/NVlabs/Fast-dLLM/issues/15)
- **Popularity:** 1,117 GitHub stars · 35 Hugging Face likes · 2,403 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/NVlabs/Fast-dLLM/issues/43) · [2](https://github.com/NVlabs/Fast-dLLM/issues/36) · [3](https://github.com/NVlabs/Fast-dLLM/issues/11)

### FLUNG 8B

**neural-model** · by Black Forest Labs · 9.0B total (7.9B non-embedding) params · needs about 18 GB of memory (estimate) · runs on nvidia · licence: CC BY-NC 4.0 (non-commercial research use) · released 2026-12 · active

- **What it does:** Chat and general text generation by drafting 128-token blocks as noise and refining them in parallel, rather than one token at a time.
- **Good at:** Math, code and instruction following at open-source diffusion-model level; decodes several tokens per forward pass.
- **Weak at:** Not for commercial or production use; the authors describe it as a research artifact.
- **What people say:** One thread asks whether it can be used for LaTeX editing and code fixing, and the authors reply that it was post-trained for chat and can be prompted for both.
- **Links:** [Hugging Face](https://huggingface.co/black-forest-labs/flung-8b)
- **Discussion:** [1](https://huggingface.co/black-forest-labs/flung-8b/discussions/4)

### LFM2.5-Encoder-350M-Diffusion

**neural-model** · by Liquid AI · 350M params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: LFM Open Licence 1.0 (custom) · released 2026-07 · active

- **What it does:** A bidirectional encoder fine-tuned on 1.39M conversations as a masked-diffusion chat model that unmasks tokens by confidence instead of writing left to right; a CPU-only demo Space exists.
- **Good at:** The smallest instruction-following diffusion model, runnable on a CPU.
- **Weak at:** 350M is limited in reasoning; custom licence.
- **Research note (no link, unverified):** Recently released with modest downloads.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-Diffusion)
- **Family** (as declared on Hugging Face): fine-tuned from [LFM2.5-Encoder (230M, 350M)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#lfm25-encoder-230m-350m)
- **Popularity:** 30 Hugging Face likes · 1,214 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “A full fine-tune of LFM2.5-Encoder-350M as a masked-diffusion instruction model that generates text by iteratively unmasking tokens instead of decoding left to right.” [source](https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-Diffusion)

### LLaDA-8B Core ML port (mlboydaisuke)

**neural-model** · by mlboydaisuke (community) · 8B params · needs about 6.3 GB of memory (estimate) · runs on apple, phone · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** Core ML conversion of LLaDA-8B for Apple devices, one of the few diffusion LMs outside CUDA/PyTorch stacks.
- **Good at:** Running a diffusion LM on-device on Apple silicon.
- **Weak at:** Single-author port; speed and memory not documented on the card.
- **Research note (no link, unverified):** Tiny following (2 likes), noteworthy mainly as proof that Core ML runs masked-diffusion decoding.
- **Links:** [Hugging Face](https://huggingface.co/mlboydaisuke/LLaDA-8B-dLLM-CoreAI)
- **Family** (as declared on Hugging Face): quantized from [d3LLM/d3LLM_LLaDA](https://huggingface.co/d3LLM/d3LLM_LLaDA)
- **Popularity:** 2 Hugging Face likes · 93 recent downloads · licence on record: apache-2.0

### LLaDA-8B-Instruct

**neural-model** · by GSAI-ML (Renmin University / Ant) · 8B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2025-02 · maintained

- **What it does:** The first large diffusion language model trained from scratch (masked diffusion) that is competitive with autoregressive 8B models in instruction following; bf16 needs about 16 GB, and a CPU engine runs Q4 GGUF builds.
- **Good at:** The best-documented open dLLM for research; large ecosystem of derivative work.
- **Weak at:** Plain Transformers loading can segfault on Transformers 5; flash-attention and chat-template questions; no native llama.cpp path.
- **What people say:** One report: AutoModel loading hard-segfaults on transformers 5.x while working with an older pin. Another thread announces diffuse-cpp, a CPU GGUF engine with Q4_K_M for LLaDA and Dream.
- **Links:** [Hugging Face](https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct) · [Repo](https://github.com/ML-GSAI/LLaDA) · [Paper](https://arxiv.org/abs/2502.09992)
- **Discussion:** [1](https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct/discussions/20) · [2](https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct/discussions/17)
- **Popularity:** 4,029 GitHub stars · 364 Hugging Face likes · 100,226 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49786908) · [2](https://github.com/ML-GSAI/LLaDA/issues/23) · [3](https://github.com/ML-GSAI/LLaDA/issues/42) · [4](https://github.com/ML-GSAI/LLaDA/issues/90) · [5](https://github.com/ML-GSAI/LLaDA/issues/119)

### LLaDA-MoE-7B-A1B-Instruct

**neural-model** · by inclusionAI (Ant Group) · 7B MoE (about 1B active) params · needs about 4.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** The first open mixture-of-experts diffusion LLM, with a trajectory-distilled variant for faster inference; GGUF builds exist (about 4.5 GB at Q4 per earlier project notes).
- **Good at:** Small active parameters make it fast on modest hardware.
- **Weak at:** Superseded by the LLaDA2.x line; llama.cpp support requests are open.
- **What people say:** The GitHub request for LLaDA2.0 support in llama.cpp shows demand for mainstream runtime support, which does not yet exist.
- **Links:** [Hugging Face](https://huggingface.co/inclusionAI/LLaDA-MoE-7B-A1B-Instruct)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/16973)
- **Popularity:** 76 Hugging Face likes · 5,158 recent downloads · licence on record: apache-2.0

### LLaDA2.1-mini (and 2.0-mini)

**neural-model** · by inclusionAI (Ant Group) · about 16B MoE (about 32 GB of bf16 shards) params · needs about 10 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Diffusion MoE with an 'editing' enhancement (it can revise tokens it already wrote) offering speed and quality modes, 32K context; the larger flash model is out of scope.
- **Good at:** More capable diffusion model than the 7B MoE, still lightweight in active parameters.
- **Weak at:** Total parameters make it around 10 GB at 4-bit (estimate); thin runtime support; parameter count inferred from file size.
- **What people say:** The LLaDA2.X repo issues are about sampling, versions and tooling.
- **Links:** [Hugging Face](https://huggingface.co/inclusionAI/LLaDA2.1-mini) · [Repo](https://github.com/inclusionAI/LLaDA2.X)
- **Discussion:** [1](https://github.com/inclusionAI/LLaDA2.X/issues/6)
- **Popularity:** 535 GitHub stars · 128 Hugging Face likes · 15,318 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/inclusionAI/LLaDA2.X/issues/4)

### Nemotron-Labs-Diffusion (3B, 8B, 14B)

**neural-model** · by NVIDIA · 3B / 8B / 14B (plus 8B VLM) params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu · licence: NVIDIA Open Model License · released 2026-06 · active

- **What it does:** A 'tri-mode' family: the same weights decode autoregressively, with block diffusion, or with self-speculation (diffusion drafts, autoregression verifies with shared KV cache). NVIDIA reports large speedups on DGX Spark and GB200 with custom kernels.
- **Good at:** Flexible decoding modes and a dense 3B that fits anywhere, with an 8B and 14B for bigger cards.
- **Weak at:** NVIDIA licence rather than Apache; speed-ups are vendor-measured on NVIDIA kernels; a community RTX 3060 port was slower in diffusion modes.
- **What people say:** A Rust/CUDA prototype on an RTX 3060 12GB measured autoregressive mode faster than block diffusion and self-speculation (the latter slowest) without tuned thresholds or the drafter LoRA, though self-speculation won on one short prime-list task. The author still prefers a 9B hybrid for practical use.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-3B) · [Repo](https://github.com/NVlabs/Nemotron-Labs-Diffusion)
- **Discussion:** [1](https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-3B/discussions/4)
- **Popularity:** 99 GitHub stars · 46 Hugging Face likes · 249,173 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48479848)

### SDAR (1.7B, 4B, 8B, 30B-A3B)

**neural-model** · by JetAstra / JetLM · 1.7B / 4B / 8B / 30B-A3B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** Block-diffusion models that combine autoregressive training efficiency with parallel decoding in blocks, with several block sizes; the 1.7B, 4B and 8B fit easily.
- **Good at:** A range of sizes from a tiny 1.7B to experiment with.
- **Weak at:** Little community use; documentation is thin.
- **What people say:** GitHub users report training problems with SDAR: loss crashes to 0 when sequences exceed about 20k tokens, and the 4B model ran out of memory on a 47 GB GPU even with ZeRO 3. Others ask how to reproduce its HumanEval and MBPP evaluation.
- **Links:** [Hugging Face](https://huggingface.co/JetLM/SDAR-8B-Chat) · [Repo](https://github.com/JetAstra/SDAR) · [Paper](https://arxiv.org/abs/2510.06303)
- **Discussion:** [1](https://github.com/JetAstra/SDAR/issues/26) · [2](https://github.com/JetAstra/SDAR/issues/23) · [3](https://github.com/JetAstra/SDAR/issues/21)
- **Popularity:** 535 GitHub stars · 4 Hugging Face likes · 1,711 recent downloads · licence on record: apache-2.0

### Stable-DiffCoder-8B-Instruct

**neural-model** · by ByteDance Seed · 8B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2026-01 · active

- **What it does:** Code diffusion model built on Seed-Coder with block-diffusion continual pretraining and a clipped noise schedule; any-order modelling helps editing and structured code.
- **Good at:** Code editing and low-resource programming languages, per the authors.
- **Weak at:** Empty-output bug reported after upgrading to Transformers 5.3, with a user-proposed fix.
- **What people say:** A GitHub issue reports empty responses on some prompts after moving to Transformers 5.3; a commenter debugged it to the interaction of chat templates, block-wise generation and stricter DynamicCache rules and offered a pull request.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/Stable-DiffCoder-8B-Instruct) · [Repo](https://github.com/ByteDance-Seed/Stable-DiffCoder) · [Paper](https://arxiv.org/abs/2601.15892)
- **Family** (as declared on Hugging Face): fine-tuned from [ByteDance-Seed/Stable-DiffCoder-8B-Base](https://huggingface.co/ByteDance-Seed/Stable-DiffCoder-8B-Base)
- **Discussion:** [1](https://github.com/ByteDance-Seed/Stable-DiffCoder/issues/1)
- **Popularity:** 85 GitHub stars · 145 Hugging Face likes · 928 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/ByteDance-Seed/Stable-DiffCoder/issues/2)

### W1-4B-dLLM-Base

**neural-model** · by WhaletechAI · 4B params · needs about 9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: not stated on card · released 2026-04 · active

- **What it does:** Base 4B diffusion language model from a new lab, with a 31B-A3B preview sibling (MIT) announced in 2026-07.
- **Good at:** Another from-scratch dLLM at a small size.
- **Weak at:** Base only; no licence on the 4B card; unverified.
- **Research note (no link, unverified):** 15 likes.
- **Links:** [Hugging Face](https://huggingface.co/WhaletechAI/W1-4B-dLLM-Base)
- **Popularity:** 15 Hugging Face likes

### WeDLM-8B-Instruct

**neural-model** · by Tencent · 8B (7B too) params · needs about 5.5 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 (card); GitHub lists 'other' · released 2025-12 · maintained

- **What it does:** Diffusion-style parallel decoding using standard causal attention, so it works with a normal KV cache, FlashAttention and PagedAttention; the card claims multi-fold speedups over a tuned vLLM Qwen3-8B on math reasoning (vendor claim).
- **Good at:** Production-friendly diffusion decoding that reuses AR serving infrastructure.
- **Weak at:** Needs a custom engine and flash-attn build; GitHub issues report bfloat16 and rope-scaling bugs and CUDA/flash-attn version conflicts.
- **What people say:** Issues are about environment setup: a bfloat16 error in the model runner, rope_scaling bugs, and torch/CUDA/flash-attn mismatches.
- **Links:** [Hugging Face](https://huggingface.co/tencent/WeDLM-8B-Instruct) · [Repo](https://github.com/tencent/WeDLM) · [Paper](https://arxiv.org/abs/2512.22737)
- **Discussion:** [1](https://github.com/tencent/WeDLM/issues/27) · [2](https://github.com/tencent/WeDLM/issues/24)
- **Popularity:** 658 GitHub stars · 302 Hugging Face likes · 559 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47085351) · [2](https://github.com/Tencent/WeDLM/issues/19) · [3](https://github.com/Tencent/WeDLM/issues/4)

### CoDA-1.7B-Instruct

**neural-model** · by Salesforce AI Research · 1.7B params · needs about 1.5 GB of memory (estimate) · runs on nvidia, cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-10 · stale

- **What it does:** Lightweight code diffusion model with bidirectional context for completion and infilling.
- **Good at:** Tiny code-diffusion experiments.
- **Weak at:** Non-commercial, a v0 release.
- **What people say:** One thread reports gibberish output from a Swift/MLX reimplementation and asks whether the weights are corrupted; the maintainer asks for the transformers version and suggests an older release.
- **Links:** [Hugging Face](https://huggingface.co/Salesforce/CoDA-v0-Instruct) · [Paper](https://huggingface.co/papers/2510.03270)
- **Discussion:** [1](https://huggingface.co/Salesforce/CoDA-v0-Instruct/discussions/5)
- **Popularity:** 60 Hugging Face likes · 306 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Welcome to CoDA, Salesforce AI Research's diffusion-based language model designed for powerful code generation and bidirectional context understanding, presented in the paper CoDA: Coding LM via Diffusion Adaptation.” “CoDA leverages discrete diffusion processes to enable understanding of both past and future tokens, making it uniquely suited for code completion and generation tasks where context flows in both directions.” [source](https://huggingface.co/Salesforce/CoDA-v0-Instruct)

## Where to watch

- huggingface.co/inclusionAI
- huggingface.co/nvidia (Nemotron-Labs-Diffusion)
- huggingface.co/google (DiffusionGemma)
- huggingface.co/dllm-hub
- github.com/VILA-Lab/Awesome-DLMs
- github.com/ZHZisZZ/dllm
- github.com/dllm-labs/mojo-dllm
- r/LocalLLaMA
- arxiv: diffusion language model surveys
