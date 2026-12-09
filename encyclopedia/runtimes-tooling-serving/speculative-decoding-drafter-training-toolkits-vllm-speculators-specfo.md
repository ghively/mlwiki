# Speculative-decoding drafter training toolkits (vLLM speculators, SpecForge, AngelSlim)

*Family: [Runtimes, tooling & serving](README.md) · 7 entries · maturity: moving-fast · researched 2026-12-02*

Train a small draft model or extra heads for a target LLM so the serving engine can guess several tokens ahead and verify them, making generation faster without changing the output.

**Uses:** Training an EAGLE-3 or similar drafter for a fine-tuned or private model; Adding MTP or Medusa-style heads to a model; Producing drafters that load into vLLM, SGLang or llama.cpp

## State of play

Three toolkits dominate: vLLM Speculators (Apache-2.0, trains EAGLE-3, DFlash, DSpark, P-EAGLE and native MTP fine-tuning for vLLM), SGLang's SpecForge (MIT, EAGLE3 plus a fast-growing list of newer methods) and Tencent's AngelSlim with its AngelSpec trainer. The original research repos, EAGLE and Medusa, are still referenced but the maintainers of EAGLE point users to SpecForge. On the consuming side llama.cpp now loads draft-eagle3, DFlash-family and MTP drafters alongside plain draft models and n-gram drafting. Training usually assumes several data-center GPUs and targets large models; tiny-GPU recipes are thin. Issue trackers show recurring problems with data pipelines, chat templates on new models and a gap between acceptance rates seen in training and in serving.

## What's still missing

Almost no worked recipe for training a drafter on one 16 GB GPU; the toolkits assume multi-GPU nodes and the quantized small-model case is undocumented.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AngelSlim / AngelSpec](#angelslim--angelspec) | library | ? | ? | nvidia | custom 'License for AngelSlim' (not a standard licence; read the LICENSE file) | active |
| [EAGLE (EAGLE-1, 2 and 3 reference code)](#eagle-eagle-1-2-and-3-reference-code) | library | ? | ? | nvidia | Apache-2.0 | maintained |
| [llama.cpp speculative decoding (drafter consumer)](#llamacpp-speculative-decoding-drafter-consumer) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [NVIDIA Model Optimizer (ModelOpt)](#nvidia-model-optimizer-modelopt) | library | ? | ? | nvidia | Apache-2.0 | active |
| [SpecForge](#specforge) | library | ? | ? | nvidia | MIT | active |
| [vLLM Speculators](#vllm-speculators) | library | ? | ? | nvidia | Apache-2.0 | active |
| [Medusa](#medusa) | library | ? | ? | nvidia | Apache-2.0 | stale |

## Entries

### AngelSlim / AngelSpec

**library** · by Tencent · memory need unknown · runs on nvidia · licence: custom 'License for AngelSlim' (not a standard licence; read the LICENSE file) · released 2025 · active

- **What it does:** A model-compression toolkit that bundles quantization (FP8, INT4 GPTQ/AWQ, NVFP4, ternary methods) with AngelSpec, a torch-native trainer for draft models covering EAGLE3, MTP plus TTT and the DFly variants, for LLMs, VLMs and audio models.
- **Good at:** One toolkit for both quantizing a model and training its drafter; supports Hunyuan, Qwen3, DeepSeek and Kimi targets.
- **Weak at:** The quickstart assumes 8 GPUs (4 inference, 4 training) with the vLLM backend and mooncake-transfer-engine; the licence is non-standard.
- **Research note (no link, unverified):** The project reports very frequent releases through late November 2026.
- **Links:** [Repo](https://github.com/Tencent/AngelSlim)
- **Popularity:** 1,853 GitHub stars
- **Discussions that name it:** [1](https://github.com/Tencent/AngelSlim/issues/163)

### EAGLE (EAGLE-1, 2 and 3 reference code)

**library** · by SafeAILab · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025 · maintained

- **What it does:** Official research implementation of EAGLE speculative decoding; EAGLE-3 fuses low, mid and high level features and training is run with DeepSpeed.
- **Good at:** The reference for what EAGLE checkpoints should look like; merged into vLLM, SGLang and TensorRT-LLM.
- **Weak at:** Training instructions in the README are thin, and the maintainers themselves recommend SpecForge for EAGLE-3 training.
- **Research note (no link, unverified):** The README itself says its code recognizes only official EAGLE-3 checkpoints and points to SpecForge for out-of-the-box training.
- **Links:** [Repo](https://github.com/SafeAILab/EAGLE)
- **Popularity:** 2,587 GitHub stars
- **Discussions that name it:** [1](https://github.com/SafeAILab/EAGLE/issues/194) · [2](https://github.com/SafeAILab/EAGLE/issues/251) · [3](https://github.com/SafeAILab/EAGLE/issues/244)

### llama.cpp speculative decoding (drafter consumer)

**library** · by ggml-org / community · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023 · active

- **What it does:** Loads drafters with --spec-type: a plain small draft model, draft-eagle3, DFlash-family heads, MTP heads, or draftless n-gram methods. EAGLE-3 and DFlash checkpoints must be converted against the target model directory.
- **Good at:** Lets drafters trained with the toolkits above run on consumer hardware; n-gram modes need no extra model.
- **Weak at:** A mismatched spec type silently disables drafting; draft-dspark currently supports only Qwen3 backbones.
- **Research note (no link, unverified):** The docs page is the source for flags.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp) · [Home](https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ggml-org/llama.cpp/pull/22673) · [2](https://news.ycombinator.com/item?id=47841456) · [3](https://news.ycombinator.com/item?id=39463578)

### NVIDIA Model Optimizer (ModelOpt)

**library** · by NVIDIA · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2024 · active

- **What it does:** Library for quantization, pruning, distillation and speculative decoding (draft modules trained with Hugging Face or Megatron-LM), exporting to TensorRT-LLM, vLLM and SGLang.
- **Good at:** Production NVIDIA path; recent blogs cover training standalone drafters for Qwen models.
- **Weak at:** Tied to NVIDIA tooling; the repo page does not list specific draft methods.
- **Links:** [Repo](https://github.com/NVIDIA/Model-Optimizer)
- **Popularity:** 5,715 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/NVIDIA/Model-Optimizer/pull/2779) · [2](https://github.com/NVIDIA/Model-Optimizer/pull/2746) · [3](https://github.com/NVIDIA/Model-Optimizer/pull/3502) · [4](https://github.com/NVIDIA/Model-Optimizer/pull/2740) · [5](https://github.com/NVIDIA/Model-Optimizer/pull/2736)

### SpecForge

**library** · by SGLang project · n/a (drafters are small) params · memory need unknown · runs on nvidia · licence: MIT · released 2025 · active

- **What it does:** Framework to train speculative-decoding drafters and port them to SGLang. Lists EAGLE3, P-EAGLE, DFlash, DFlash2, DSpark and others, with data, tensor and sequence parallel topologies and published drafter bundles (SpecBundle).
- **Good at:** Out-of-the-box EAGLE-3 training with pre-built example configs for Qwen3 4B to 30B-A3B, and a steady stream of newer methods.
- **Weak at:** Hardware needs are not stated; the repo asks for MoE drafter support and better docs; chat templates and loss masks on newest model families have been reported wrong.
- **What people say:** Open issues describe a gap between acceptance rates measured in training and at inference, difficulty reproducing a Qwen 3.6 DFlash run, and a chat template not applied correctly to recent models. Titles only; bodies not read.
- **Links:** [Repo](https://github.com/sgl-project/SpecForge)
- **Discussion:** [1](https://github.com/sgl-project/SpecForge/issues/560) · [2](https://github.com/sgl-project/SpecForge/issues/533) · [3](https://github.com/sgl-project/SpecForge/issues/551)
- **Popularity:** 1,305 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/sgl-project/SpecForge/issues/455)

### vLLM Speculators

**library** · by vLLM project · n/a (drafters are small) params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025 · active

- **What it does:** Library for training speculative-decoding draft models and exporting them to vLLM. Supports EAGLE-3, DFlash, DSpark, P-EAGLE and fine-tuning native MTP heads, for dense, MoE and vision-language targets.
- **Good at:** Clean path from training to vllm serve; covers many drafter designs in one library.
- **Weak at:** Hardware needs are not stated and benchmarks cited are on Hopper GPUs; no tagged release shown on the repo page; fast churn.
- **What people say:** The tracker shows a DFlash drafter with full-attention layers being served with causal attention in vLLM (lowering acceptance), a default draft config that builds a full-MHA draft for MLA models, and a data command that exits 0 when every request fails. Titles only; bodies not read.
- **Links:** [Repo](https://github.com/vllm-project/speculators) · [Home](https://docs.vllm.ai/projects/speculators)
- **Discussion:** [1](https://github.com/vllm-project/speculators/issues/1232) · [2](https://github.com/vllm-project/speculators/issues/1175) · [3](https://github.com/vllm-project/speculators/issues/1372)
- **Popularity:** 985 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Speculators is a library for training speculative decoding draft models that deploy directly to LLM inference engines like vLLM.” “Speculative decoding is a lossless technique that speeds up LLM inference by using a smaller, faster draft model (i.e. "the speculator") to propose tokens, which are then verified by the larger base model, reducing latency without compromising output quality.” [source](https://github.com/vllm-project/speculators)
- **Discussions that name it:** [1](https://github.com/vllm-project/speculators/pull/354) · [2](https://github.com/vllm-project/speculators/pull/480) · [3](https://github.com/vllm-project/speculators/pull/452) · [4](https://github.com/vllm-project/speculators/pull/495) · [5](https://github.com/vllm-project/speculators/pull/143)

### Medusa

**library** · by FasterDecoding (Princeton, Together and others) · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2023 · stale

- **What it does:** Adds extra decoding heads to a model to predict several future tokens, verified with tree attention; Medusa-1 freezes the base model, Medusa-2 trains the whole model.
- **Good at:** Simple idea, trains only small heads, self-distillation works without the original data.
- **Weak at:** Inference supports single GPU, batch size 1 only; the latest news item on the page is from January 2024.
- **Research note (no link, unverified):** EAGLE-style drafters have largely replaced it in new work.
- **Links:** [Repo](https://github.com/FasterDecoding/Medusa)
- **Popularity:** 2,775 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Medusa is a simple framework that democratizes the acceleration techniques for LLM generation with multiple decoding heads.” [source](https://github.com/FasterDecoding/Medusa)

## Where to watch

- vllm-project/speculators
- sgl-project/SpecForge (SpecBundle)
- Tencent/AngelSlim
- SafeAILab/EAGLE
- llama.cpp docs/speculative.md
- NVIDIA Model Optimizer blog
