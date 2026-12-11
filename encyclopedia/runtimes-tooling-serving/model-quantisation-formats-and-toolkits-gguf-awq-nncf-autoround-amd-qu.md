# Model quantisation formats and toolkits (GGUF, AWQ, NNCF, AutoRound, AMD Quark, llm-compressor, SVDQuant, REAP expert pruning)

*Family: [Runtimes, tooling & serving](README.md) · 22 entries · maturity: moving-fast · researched 2026-12-02*

Shrink model weights (and sometimes experts or activations) to fewer bits so larger models fit in 16 GB or less.

**Uses:** make a 7-30B model fit a consumer GPU or laptop; build a GGUF for llama.cpp; produce vLLM-ready FP8 or INT4 checkpoints; 4-bit diffusion models; trim Mixture-of-Experts models by removing experts

## State of play

GGUF with its K-quant and IQ-quant family is the de facto local-inference format, and Unsloth's per-layer Dynamic GGUFs plus ik_llama.cpp's extra IQK and trellis quants push quality at low bits. For GPU serving, vLLM's llm-compressor (which adopted the deprecated AutoAWQ), GPTQModel, Intel's AutoRound, NVIDIA Model Optimizer and AMD Quark all emit INT4, FP8 and microscaling FP4 formats for their own hardware; NNCF does the same for OpenVINO on Intel. ExLlamaV3's EXL3 uses a trellis method for very low bit rates on NVIDIA cards, SVDQuant/Nunchaku does 4-bit for diffusion transformers, and REAP removes whole experts from MoE models rather than lowering bits. Open problems are kernels (some schemes such as MXFP4 have none yet), new-architecture support after each model release, and calibration data that flatters wiki-style text.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AMD Quark](#amd-quark) | library | ? | ? | amd, nvidia, cpu | MIT | maintained |
| [AutoRound](#autoround) | library | ? | ? | nvidia, cpu | Apache-2.0 | active |
| [AWQ (llm-awq)](#awq-llm-awq) | library | ? | ? | nvidia, apple | MIT | maintained |
| [bitnet.cpp (1-bit and ternary models)](#bitnetcpp-1-bit-and-ternary-models) | library | 1 GB | ≤16 GB | cpu, nvidia, phone | MIT | active |
| [bitsandbytes, HQQ, TorchAO, optimum-quanto](#bitsandbytes-hqq-torchao-optimum-quanto) | library | ? | ? | nvidia, amd, cpu | bitsandbytes MIT; HQQ Apache-2.0; optimum-quanto Apache-2.0; TorchAO not detected by GitHub (check repo) | active |
| [ExLlamaV3 and the EXL3 format](#exllamav3-and-the-exl3-format) | library | 6 GB | ≤16 GB | nvidia | MIT | active |
| [GGUF format with llama.cpp quant types (K-quants, IQ-quants, MXFP4, NVFP4)](#gguf-format-with-llamacpp-quant-types-k-quants-iq-quants-mxfp4-nvfp4) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | MIT | active |
| [GPTQ and GPTQModel](#gptq-and-gptqmodel) | library | ? | ? | nvidia, amd, apple, cpu, npu | GPTQ reference Apache-2.0; GPTQModel Apache-2.0 with an optional AGPL-3.0 kernel | maintained |
| [ik_llama.cpp (IQK and trellis quants)](#ik_llamacpp-iqk-and-trellis-quants) | library | 8 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [llm-compressor](#llm-compressor) | library | ? | ? | nvidia | Apache-2.0 | active |
| [NNCF (OpenVINO weight compression)](#nncf-openvino-weight-compression) | library | ? | ? | cpu, nvidia, npu | Apache-2.0 | active |
| [NVIDIA Model Optimizer](#nvidia-model-optimizer) | library | ? | ? | nvidia | Apache-2.0 | active |
| [Qwen3-30B-A3B (Q4_K_M GGUF)](#qwen3-30b-a3b-q4_k_m-gguf) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3-32B (Q4_K_M GGUF)](#qwen3-32b-q4_k_m-gguf) | neural-model | 21 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3-Coder-30B-A3B-Instruct (Q4_K_M GGUF)](#qwen3-coder-30b-a3b-instruct-q4_k_m-gguf) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen4-35B-A3B GGUF (Unsloth)](#qwen4-35b-a3b-gguf-unsloth) | neural-model | 18 GB | 32 GB class | cpu, nvidia, amd, apple | apache-2.0 | active |
| [REAP (Router-weighted Expert Activation Pruning)](#reap-router-weighted-expert-activation-pruning) | library | ? | ? | nvidia | Apache-2.0 | maintained |
| [SVDQuant (DeepCompressor)](#svdquant-deepcompressor) | library | ? | ? | nvidia | Apache-2.0 | maintained |
| [Swift Inkling 2 Mini GSQ-RCO GGUF](#swift-inkling-2-mini-gsq-rco-gguf) | neural-model | 10 GB | ≤16 GB | cpu, nvidia, apple | apache-2.0 | active |
| [Tess-4.5-26B-A3B-GGUF](#tess-45-26b-a3b-gguf) | neural-model | 17.6 GB | 32 GB class | apple, nvidia | Apache-2.0 | active |
| [Unsloth Dynamic GGUFs](#unsloth-dynamic-ggufs) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | weights follow the base model licence | active |
| [AutoAWQ](#autoawq) | library | ? | ? | nvidia | MIT | superseded |

## Entries

### AMD Quark

**library** · by AMD · memory need unknown · runs on amd, nvidia, cpu · licence: MIT · released 2024-06 · maintained

- **What it does:** Cross-platform quantisation toolkit for PyTorch and ONNX models covering INT4, INT8, OCP FP8, MXFP4/6/8 and block-floating-point formats with AWQ, GPTQ and Qronos algorithms; can export ONNX, safetensors or a GGUF Q4_1.
- **Good at:** Quantising for AMD GPUs and OCP microscaling formats; FP8 KV-cache quantisation.
- **Weak at:** Project says it is not yet set up to take community issues or pull requests; ROCm builds are Linux-only.
- **Links:** [Repo](https://github.com/amd/Quark)
- **Popularity:** 193 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “AMD Quark is a comprehensive cross-platform toolkit designed to simplify and enhance the quantization of deep learning models.” [source](https://github.com/amd/Quark)
- **Discussions that name it:** [1](https://github.com/amd/Quark/issues/24) · [2](https://github.com/amd/Quark/issues/15) · [3](https://github.com/amd/Quark/issues/5)

### AutoRound

**library** · by Intel · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-01 · active

- **What it does:** Post-training quantisation toolkit using signed gradient descent rounding (SignRound) for low-bit and mixed-bit LLM and VLM quants, exporting to AutoRound, AutoAWQ, AutoGPTQ, llm-compressor and GGUF formats.
- **Good at:** Good low-bit (even 2-bit) quality for the tuning effort; runs on Intel CPUs, XPUs, Gaudi and NVIDIA; MoE and VLM support; GGUF export.
- **Weak at:** Some schemes lack real kernels (MXFP4); several features such as RRQ and AutoScheme are experimental; a low-GPU-memory mode trades speed for VRAM.
- **What people say:** Issue threads include Windows triton setup and a hang while packing a large MoE model, typical of quantising new architectures.
- **Links:** [Repo](https://github.com/intel/auto-round)
- **Discussion:** [1](https://github.com/intel/auto-round/issues/1701)
- **Popularity:** 1,714 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48582176) · [2](https://news.ycombinator.com/item?id=47976824) · [3](https://news.ycombinator.com/item?id=48772153)

### AWQ (llm-awq)

**library** · by MIT Han Lab · memory need unknown · runs on nvidia, apple · licence: MIT · released 2023-06 · maintained

- **What it does:** Activation-aware weight quantisation that protects the few weights that matter most to produce 4-bit weight-only checkpoints; the reference implementation behind a format widely supported by vLLM, SGLang and MLX.
- **Good at:** Strong 4-bit quality with small calibration sets; broad runtime support.
- **Weak at:** Reference repo last pushed July 2025; day-to-day quantising has moved to llm-compressor and AutoRound.
- **What people say:** The popular AutoAWQ wrapper was archived and deprecated in May 2025 with a pointer to llm-compressor; MLX-LM now supports AWQ on Mac.
- **Links:** [Repo](https://github.com/mit-han-lab/llm-awq) · [Paper](https://arxiv.org/abs/2306.00978)
- **Discussion:** [1](https://github.com/casper-hansen/AutoAWQ)
- **Popularity:** 3,675 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/mit-han-lab/llm-awq/issues/73) · [2](https://github.com/mit-han-lab/llm-awq/issues/2) · [3](https://github.com/mit-han-lab/llm-awq/pull/72) · [4](https://github.com/mit-han-lab/llm-awq/pull/254)

### bitnet.cpp (1-bit and ternary models)

**library** · by Microsoft · 2.4B (BitNet b1.58 2B4T) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: MIT · released 2024-08 · active

- **What it does:** Inference framework with kernels for 1.58-bit ternary LLMs on CPU and GPU, plus official BitNet 2B4T and tiny BitNet embedding models; built on llama.cpp.
- **Good at:** Very low memory and energy for models trained natively in ternary.
- **Weak at:** Only a few natively trained ternary models exist; kernel support is uneven across ARM and x86; NPU support not available yet.
- **What people say:** Users ask for a persistent server mode and report build and library-path problems on odd setups such as proot Debian.
- **Links:** [Repo](https://github.com/microsoft/BitNet)
- **Discussion:** [1](https://github.com/microsoft/BitNet/issues/206)
- **Popularity:** 42,597 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48198412) · [2](https://github.com/microsoft/BitNet/issues/27)

### bitsandbytes, HQQ, TorchAO, optimum-quanto

**library** · by bitsandbytes foundation; Dropbox / Mobius Labs; PyTorch; Hugging Face · memory need unknown · runs on nvidia, amd, cpu · licence: bitsandbytes MIT; HQQ Apache-2.0; optimum-quanto Apache-2.0; TorchAO not detected by GitHub (check repo) · released 2021-06 · active

- **What it does:** PyTorch-native quantisation backends: bitsandbytes gives 8-bit and 4-bit (NF4) loading and QLoRA; HQQ is calibration-free; TorchAO provides PyTorch-native quantisation for training and inference; optimum-quanto is the Hugging Face backend used by diffusers and the transformers quantised KV cache.
- **Good at:** Load-time quantisation with no separate conversion step; QLoRA fine-tuning on one 16-24 GB GPU.
- **Weak at:** Generally slower or less portable than purpose-built formats such as GGUF or EXL3 for pure inference.
- **Research note (no link, unverified):** kvpress's docs name optimum-quanto as the way to quantise the cache.
- **Links:** [Repo](https://github.com/bitsandbytes-foundation/bitsandbytes)
- **Popularity:** 8,563 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/bitsandbytes-foundation/bitsandbytes/issues/252) · [2](https://github.com/bitsandbytes-foundation/bitsandbytes/issues/112)

### ExLlamaV3 and the EXL3 format

**library** · by community (turboderp) · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-04 · active

- **What it does:** Inference and conversion library for the EXL3 format, a streamlined variant of QTIP trellis quantisation that can hit fractional bits-per-weight targets and supports 2-8 bit KV cache quantisation.
- **Good at:** High quality at very low bit rates on one or several consumer NVIDIA GPUs; MoE expert offload to CPU RAM.
- **Weak at:** NVIDIA-only with a CUDA build step; conversion of 70B-class models takes hours; some architectures unsupported (for example Gemma 4 small models at the time of checking).
- **What people say:** A multi-GPU user running a flash MoE model reported VRAM use creeping up between minor releases and having to lower context or experts offloaded.
- **Links:** [Repo](https://github.com/turboderp-org/exllamav3) · [Paper](https://arxiv.org/abs/2406.11235)
- **Discussion:** [1](https://github.com/turboderp-org/exllamav3/issues/388)
- **Popularity:** 1,900 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/turboderp-org/exllamav3/issues/565) · [2](https://github.com/turboderp-org/exllamav3/issues/84)

### GGUF format with llama.cpp quant types (K-quants, IQ-quants, MXFP4, NVFP4)

**library** · by ggml-org (Georgi Gerganov and community) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: MIT · released 2023-08 · active

- **What it does:** Single-file, memory-mappable model format carrying tensors plus metadata and tokenizer, with block quantisation types from legacy Q4_0 through K-quants, importance-matrix IQ-quants, ternary and microscaling 4-bit types.
- **Good at:** Runs almost anywhere llama.cpp runs; huge ecosystem of ready-made quants; imatrix IQ types preserve usability down to about 2-3 bits per weight.
- **Weak at:** Tensors limited to four dimensions and short names; tokenizer embedding can be less exact than the original; no standard way yet to embed LoRA metadata or a compute graph.
- **What people say:** Practitioners treat 'which GGUF quant' as the main local-model decision. New architectures routinely hit eval bugs (Gemma 4 'unused' tokens, full prompt reprocessing on sliding-window and recurrent models) in the first weeks.
- **Links:** [Repo](https://github.com/ggml-org/ggml) · [Home](https://github.com/ggml-org/ggml/blob/master/docs/gguf.md)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/21831) · [2](https://github.com/ggml-org/llama.cpp/issues/21321)
- **Popularity:** 16,305 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ggml-org/ggml/pull/302) · [2](https://github.com/ggml-org/ggml/issues/220)

### GPTQ and GPTQModel

**library** · by IST Austria (GPTQ) and ModelCloud (GPTQModel) · memory need unknown · runs on nvidia, amd, apple, cpu, npu · licence: GPTQ reference Apache-2.0; GPTQModel Apache-2.0 with an optional AGPL-3.0 kernel · released 2022-10 · maintained

- **What it does:** GPTQ is the classic second-order post-training weight quantiser; GPTQModel is the actively maintained toolkit covering GPTQ, AWQ, QQQ, GGUF and EoRA accuracy-recovery adapters, with Marlin kernels on Ampere or newer.
- **Good at:** Broadest hardware list (CUDA, ROCm, Intel XPU, Ascend, Apple silicon via MLX, CPU) and very large format coverage.
- **Weak at:** The reference GPTQ repo was last pushed in March 2024; GPTQModel releases carry breaking changes and strict Transformers and PyTorch version pins.
- **Research note (no link, unverified):** The README itself notes that external engines accept only specific method and format combinations.
- **Links:** [Repo](https://github.com/ModelCloud/GPTQModel) · [Paper](https://arxiv.org/abs/2210.17323)
- **Popularity:** 1,298 GitHub stars
- **Discussions that name it:** [1](https://github.com/ModelCloud/GPTQModel/pull/2235) · [2](https://github.com/ModelCloud/GPTQModel/issues/1977)

### ik_llama.cpp (IQK and trellis quants)

**library** · by community (Iwan Kawrakow) · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-06 · active

- **What it does:** llama.cpp fork adding IQ*_K quants, trellis-based IQ*_KT types and heavy CPU and hybrid CPU-GPU Mixture-of-Experts optimisations (experts resident in CPU RAM, dynamic expert cache).
- **Good at:** Squeezing big MoE models onto one consumer GPU plus lots of RAM at high quality per bit.
- **Weak at:** Maintainers will not fix ROCm, Vulkan, Metal or old NVIDIA issues; some options such as run-time repacking misbehave with CPU experts; its quants are not loadable by mainline llama.cpp.
- **What people say:** Issue threads with a hundred comments cover RoPE-cache quality problems on GLM, illegal-memory-access crashes and requests for tool-calling support on new thinking models.
- **Links:** [Repo](https://github.com/ikawrakow/ik_llama.cpp)
- **Discussion:** [1](https://github.com/ikawrakow/ik_llama.cpp/issues/893)
- **Popularity:** 3,464 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49689859) · [2](https://news.ycombinator.com/item?id=49404456)

### llm-compressor

**library** · by vLLM project · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-06 · active

- **What it does:** Library for quantising and sparsifying models for vLLM: RTN, GPTQ, AWQ, SmoothQuant, AutoRound, rotation methods, FP8, NVFP4 and MXFP formats, KV-cache and attention quantisation and REAP expert pruning; saves in compressed-tensors format.
- **Good at:** Standard production route to vLLM-ready INT4, INT8 and FP8 models; handles very large models through sequential onloading.
- **Weak at:** Output is meant for vLLM, so other runtimes may not load it; users have hit confusing size results and per-model AWQ and GPTQ failures on new architectures.
- **What people say:** One user reported an AWQ run that produced larger files; a maintainer replied that the compressed-tensors format is built for vLLM, and the user said vLLM crashed for them on prosumer hardware.
- **Links:** [Repo](https://github.com/vllm-project/llm-compressor)
- **Discussion:** [1](https://github.com/vllm-project/llm-compressor/issues/1566)
- **Popularity:** 4,008 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “HIGGS mixed-precision quantization: HIGGS collects layer-wise MSE sensitivity data and formulates an integer linear program to select an optimal mixed-precision configuration for a target average bitwidth.” [source](https://github.com/vllm-project/llm-compressor)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49367857) · [2](https://news.ycombinator.com/item?id=49275900) · [3](https://news.ycombinator.com/item?id=48998085)

### NNCF (OpenVINO weight compression)

**library** · by Intel (OpenVINO) · memory need unknown · runs on cpu, nvidia, npu · licence: Apache-2.0 · released 2020-05 · active

- **What it does:** Neural Network Compression Framework whose weight-compression path produces INT4 and INT8 LLMs for OpenVINO and is the backend for Hugging Face Optimum Intel exports such as --weight-format int4.
- **Good at:** Best route to small LLMs on Intel CPUs, integrated GPUs and NPUs.
- **Weak at:** Some paths (TorchFX, activation sparsity) are experimental; telemetry is on by default.
- **What people say:** One thread asks how to exclude specific layers from INT8 quantisation in OpenVINO Workbench, and mentions that NNCF's ignored_scopes parameter did this.
- **Links:** [Repo](https://github.com/openvinotoolkit/nncf)
- **Discussion:** [1](https://stackoverflow.com/questions/74371046)
- **Popularity:** 1,224 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/openvinotoolkit/nncf/pull/2197) · [2](https://github.com/openvinotoolkit/nncf/pull/542) · [3](https://github.com/openvinotoolkit/nncf/pull/682) · [4](https://github.com/openvinotoolkit/nncf/pull/2117)

### NVIDIA Model Optimizer

**library** · by NVIDIA · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-04 · active

- **What it does:** Library for PTQ and quantisation-aware training or distillation, FP8 and NVFP4 checkpoints, pruning, distillation, sparsity and speculative-decoding draft training, for deployment on TensorRT-LLM, vLLM and SGLang.
- **Good at:** Blackwell-class NVFP4 and FP8 workflows with an official pipeline to NVIDIA runtimes.
- **Weak at:** Pre-1.0 so breaking changes land in minor releases; few pre-quantised checkpoints published.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/NVIDIA/Model-Optimizer)
- **Popularity:** 5,715 GitHub stars · licence on record: Apache-2.0

### Qwen3-30B-A3B (Q4_K_M GGUF)

**neural-model** · by Qwen · 30B MoE (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** MoE LLM; 18.6 GB Q4_K_M GGUF with only ~3B active params, so fast even partly on CPU.
- **Good at:** Speed per GB; good test model for quant and offload tooling.
- **Weak at:** Weaker than dense 32B on hard tasks.
- **What people say:** On an 8 GB M1 Air one commenter reports only a few tokens per second from this model, and another reports good speeds on a used server with a P40 GPU and CPU offload.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-30B-A3B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-30B-A3B](../general-purpose-local-llms/general-purpose-32-gb-class-llms-20-36b-quantized-to-fit-24-28-gb.md#qwen3-30b-a3b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50679137) · [2](https://news.ycombinator.com/item?id=50611398)
- **Popularity:** 295 Hugging Face likes · 94,579 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50679408)

### Qwen3-32B (Q4_K_M GGUF)

**neural-model** · by Qwen · 32B params · needs about 21 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Dense 32B LLM; the 19.8 GB Q4_K_M GGUF is the standard 32 GB-class quantised build (plus ~1-2 GB context).
- **Good at:** Reasoning and general chat on a 24 GB GPU or 32 GB Mac.
- **Weak at:** Little headroom for long context on 24 GB.
- **What people say:** One thread reports that the dense 32B build seems less capable than the 30B MoE model, and a reply asks whether a low context length caused looping. Users ask whether dynamic (UD) quants beat standard quants at the same size, and replies differ. Some report gibberish output in LM Studio that was resolved by a reupload and a runtime change, and others hit a Jinja template parse error with a workaround prompt.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-32B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-32B](../general-purpose-local-llms/general-purpose-32-gb-class-llms-20-36b-quantized-to-fit-24-28-gb.md#qwen3-32b)
- **Discussion:** [1](https://huggingface.co/unsloth/Qwen3-32B-GGUF/discussions/8) · [2](https://huggingface.co/unsloth/Qwen3-32B-GGUF/discussions/6) · [3](https://huggingface.co/unsloth/Qwen3-32B-GGUF/discussions/3) · [4](https://huggingface.co/unsloth/Qwen3-32B-GGUF/discussions/2)
- **Popularity:** 104 Hugging Face likes · 60,856 recent downloads · licence on record: apache-2.0

### Qwen3-Coder-30B-A3B-Instruct (Q4_K_M GGUF)

**neural-model** · by Qwen · 30B MoE (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Coding-tuned MoE; 18.6 GB Q4_K_M GGUF.
- **Good at:** Local coding agents on 32 GB machines.
- **Weak at:** General chat is weaker than the base instruct model.
- **What people say:** One commenter criticises it as an outdated non-reasoning model with a weak score on an independent index and a high hallucination rate. Another uses it as the coding agent in a two-model setup, with a planning model directing it through vLLM.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-Coder-30B-A3B-Instruct](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#qwen3-coder-30b-a3b-instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50181243) · [2](https://news.ycombinator.com/item?id=48522459)
- **Popularity:** 1,214 Hugging Face likes · 1,225,804 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49918498) · [2](https://news.ycombinator.com/item?id=50178271)

### Qwen4-35B-A3B GGUF (Unsloth)

**neural-model** · by Unsloth (quantised from Qwen) · 35B total, about 3B active (mixture of params · needs about 18 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: apache-2.0 · released 2026-12-03 · active

- **What it does:** Provides GGUF quantised builds of the Qwen4-35B-A3B image-and-text model, a mixture-of-experts language model with a vision encoder and a 1 million token context window, for local use with llama.cpp or Unsloth Desktop.
- **Good at:** Running a large sparse model locally at reduced memory cost, with optional multi-token prediction for faster generation and long-context work.
- **Weak at:** Benchmark results were not yet published on the card, so its quality versus other models is unverified; the card's memory claim comes from the vendor.
- **What people say:** One commenter ran a small quant with the vision encoder on the CPU to categorise thousands of photos and found it fine for visual tasks. Another finds it feels very fast on a MacBook Pro with the Unsloth Q4 build.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50794455) · [2](https://news.ycombinator.com/item?id=50756539)

### REAP (Router-weighted Expert Activation Pruning)

**library** · by Cerebras Research · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** One-shot method that scores each expert by router weight and activation size and deletes the least useful ones from sparse Mixture-of-Experts models, shrinking memory without lowering bit width; also available inside llm-compressor.
- **Good at:** Turns big MoE coding and agent models into smaller ones that can then be quantised again; pruned checkpoints for GLM, Qwen3-Coder, MiniMax and others are on the Hub.
- **Weak at:** Some architectures need patched model code to return router logits; the project reports accuracy still drops, and results are mostly on coding and multiple-choice style tasks.
- **What people say:** Issue threads are mainly requests to support more models (such as gpt-oss) and reproduction questions on Qwen3-30B.
- **Links:** [Repo](https://github.com/CerebrasResearch/reap) · [Paper](https://arxiv.org/abs/2510.13999)
- **Discussion:** [1](https://github.com/CerebrasResearch/reap/issues/7)
- **Popularity:** 549 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/CerebrasResearch/reap/issues/1)

### SVDQuant (DeepCompressor)

**library** · by MIT Han Lab and Nunchaku team · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024-05 · maintained

- **What it does:** Post-training 4-bit weight and activation quantisation for diffusion transformers that absorbs outliers into a small low-rank branch; DeepCompressor is the toolbox that produces the checkpoints Nunchaku runs.
- **Good at:** Makes 12-20B image models usable on 16 GB-class GPUs without CPU offload.
- **Weak at:** Needs its own kernels and per-model quantised checkpoints; new models wait for the team to quantise them.
- **What people say:** Open requests on the Nunchaku tracker ask for SVDQuant of newer Qwen-Image releases, showing users wait on the team for each new model.
- **Links:** [Repo](https://github.com/nunchux-ai/deepcompressor) · [Paper](https://arxiv.org/abs/2411.05007)
- **Discussion:** [1](https://github.com/nunchux-ai/nunchaku/issues/954)
- **Popularity:** 805 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44750448) · [2](https://github.com/nunchux-ai/deepcompressor/issues/66) · [3](https://github.com/nunchux-ai/deepcompressor/issues/49) · [4](https://github.com/nunchux-ai/deepcompressor/issues/2)

### Swift Inkling 2 Mini GSQ-RCO GGUF

**neural-model** · by UkisAI · unknown params · needs about 10 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: apache-2.0 · released 2026-11-30 · active

- **What it does:** Compact mixed-precision GGUF quantisation of Swift Inkling 2 Mini, a reasoning model trained to use fewer thinking tokens while keeping accuracy close to its base model.
- **Good at:** Producing shorter reasoning traces with less overthinking, running locally in llama.cpp-compatible tools.
- **Weak at:** Card reports benchmark results only for the BF16 model; the card gives no detailed quality figures for this quantised build.
- **What people say:** One thread reports that this quant gives worse output than the ISTA Daslab IQ3_S build, although it is faster, and advises leaving the thinking loop alone.
- **Links:** [Hugging Face](https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF)
- **Discussion:** [1](https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF/discussions/2)

### Tess-4.5-26B-A3B-GGUF

**neural-model** · by Continuity Research (Migel Tissera) · 26.4B total, 3.4B active per token params · needs about 17.6 GB of memory (estimate) · runs on apple, nvidia · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Runs the Tess-4.5 agentic coding model locally in llama.cpp, with optional vision projector and speculative-decoding draft. Built for working in a terminal, reading the working directory and the tools it is given, and keeping reasoning across agent turns.
- **Good at:** Agentic coding with declared tools, multi-turn agent loops that preserve reasoning, and long-context work.
- **Weak at:** Needs careful sandboxing when given command-running tools; the card notes no model is a guarantee against wrong actions.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/migtissera/Tess-4.5-26B-A3B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Tess-4.5-26B-A3B](../agents-safety/local-coding-agent-harnesses-and-chat-template-compatibility-openhands.md#tess-45-26b-a3b)
- **Popularity:** 40 Hugging Face likes · 13,517 recent downloads · licence on record: apache-2.0

### Unsloth Dynamic GGUFs

**library** · by Unsloth · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: weights follow the base model licence · released 2024 · active

- **What it does:** GGUF quantisations that choose a different quant type for each layer, calibrated on hand-curated chat-oriented data; Dynamic 2.0 works on dense and MoE models and later v3 versions exist.
- **Good at:** Quality at a given file size and early, fast quants for brand-new models; the default 'which GGUF' answer in many threads.
- **Weak at:** Unsloth itself warns that Wikipedia-style calibration can flatter a quant and that text-only calibration helps instruct models less; some files with f16 tensors do not load in ik_llama.cpp.
- **Research note (no link, unverified):** Their own page is candid about evaluation caveats; community usage is broad because the Hub menu and several apps default to their repos.
- **Links:** [Repo](https://github.com/unslothai/unsloth) · [Home](https://unsloth.ai/docs/basics/unsloth-dynamic-2.0-ggufs)
- **Popularity:** 80,694 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46879883) · [2](https://news.ycombinator.com/item?id=47795553) · [3](https://news.ycombinator.com/item?id=47620088)

### AutoAWQ

**library** · by community (Casper Hansen) · memory need unknown · runs on nvidia · licence: MIT · released 2023-08 · superseded

- **What it does:** Easy Python wrapper for 4-bit AWQ quantising and fast inference, now officially deprecated and archived.
- **Good at:** Was the easiest way to make AWQ checkpoints; many existing Hub checkpoints were made with it.
- **Weak at:** Read-only since May 2025; last tested with Transformers 4.51.
- **What people say:** The deprecation notice says it was adopted by the vLLM project (llm-compressor) and recommends that or MLX-LM.
- **Links:** [Repo](https://github.com/casper-hansen/AutoAWQ)
- **Discussion:** [1](https://github.com/casper-hansen/AutoAWQ)
- **Popularity:** 2,343 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “AutoAWQ implements the Activation-aware Weight Quantization (AWQ) algorithm for quantizing LLMs.” [source](https://github.com/casper-hansen/AutoAWQ)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41046726) · [2](https://github.com/casper-hansen/AutoAWQ/pull/688) · [3](https://github.com/casper-hansen/AutoAWQ/pull/508) · [4](https://github.com/casper-hansen/AutoAWQ/pull/285) · [5](https://github.com/casper-hansen/AutoAWQ/pull/706) · [6](https://github.com/casper-hansen/AutoAWQ/pull/251)

## Where to watch

- vllm-project/llm-compressor
- intel/auto-round
- ggml-org/llama.cpp discussions
- unsloth.ai/docs
- turboderp-org/exllamav3
- r/LocalLLaMA
- Hugging Face org pages for quantisers
