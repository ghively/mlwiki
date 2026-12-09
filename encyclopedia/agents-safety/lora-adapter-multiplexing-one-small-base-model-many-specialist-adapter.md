# LoRA adapter multiplexing (one small base model, many specialist adapters)

*Family: [Agents & safety](README.md) · 8 entries · maturity: growing · researched 2026-12-05*

Keep one small base model in memory and attach or switch small LoRA adapter files, one per task, so a single model acts as many specialists. Memory cost is the base plus a small adapter per task instead of a full model per task.

**Uses:** One 1B-4B base with separate adapters for extraction, summarising, classification and style; Per-user or per-customer adapters on a single local server; Swap a task adapter on a laptop or phone without reloading the base model; Mix adapters automatically (gated mixing) instead of picking one

## State of play

Multi-adapter serving is built into the mainstream servers: vLLM, SGLang and llama.cpp, plus Hugging Face PEFT for Python. The research systems that pioneered it (S-LoRA, Punica, LoRAX) are all archived read-only, so the capability has moved into general engines. On Apple platforms, the Foundation Models adapter toolkit is already in the catalog. Adapter composition research exists (LoraHub, MIT licence, composes up to many Flan-T5 task adapters without gradients; X-LoRA gating). A 2026 study of nearly 1000 user-contributed Llama 3.1 8B LoRAs on Hugging Face found adaptive merging gives limited gain over simply training a new LoRA on the same 100 examples, and that gains mostly looked like regularisation. Open collections of many small-base task adapters are scarce; the largest I opened was a community repo for a 135M SmolLM2 whose own page calls most older adapters experimental.

## What's still missing

Most serving papers and docs target 7B+ bases on datacentre GPUs, and archived repos need old CUDA stacks. I found no tested guide for hosting many adapters on a 1B-4B base on a phone or CPU-only box, and llama.cpp does not batch requests with different adapters. I found no open, well-documented library of task adapters on sub-4B bases that you could mix and match. On whether a team of adapters on a small base beats one bigger model: I found no direct evidence; the only relevant study I opened (recycled LoRAs on an 8B base) is about merging and did not compare against a bigger model.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Hugging Face PEFT adapter switching and hotswap](#hugging-face-peft-adapter-switching-and-hotswap) | library | ? | ? | cpu, nvidia | unknown | active |
| [llama.cpp LoRA adapters (llama-server hot-swap)](#llamacpp-lora-adapters-llama-server-hot-swap) | library | ? | ? | cpu, nvidia, apple, amd | unknown | active |
| [SGLang multi-LoRA serving](#sglang-multi-lora-serving) | library | ? | ? | nvidia | unknown | active |
| [vLLM multi-LoRA serving](#vllm-multi-lora-serving) | library | ? | ? | nvidia | unknown | active |
| [X-LoRA and mistral.rs per-request adapters](#x-lora-and-mistralrs-per-request-adapters) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 (xlora), MIT (mistral.rs) | maintained |
| [LoRAX (LoRA eXchange)](#lorax-lora-exchange) | library | ? | ? | nvidia | Apache-2.0 | stale |
| [Punica](#punica) | library | ? | ? | nvidia | Apache-2.0 | stale |
| [S-LoRA](#s-lora) | library | ? | ? | nvidia | Apache-2.0 | stale |

## Entries

### Hugging Face PEFT adapter switching and hotswap

**library** · by Hugging Face · base model dependent params · memory need unknown · runs on cpu, nvidia · licence: unknown · released unknown · active

- **What it does:** In PEFT you load several LoRA adapters on one base model with load_adapter, switch with set_adapter, remove with delete_adapter, and run a mixed batch where each sample uses a different adapter through adapter_names. hotswap_adapter replaces a loaded adapter's weights in place and avoids recompiling under torch.compile.
- **Good at:** The simplest Python route to many adapters on one small model, also for diffusers.
- **Weak at:** Mixed batches are inference only, shrink effective batch size per adapter, do not work with DoRA or merged adapters; docs suggest LoRAX, Punica or S-LoRA for many adapters. Hotswap needs the same PEFT method and same or fewer target layers.
- **What people say:** No practitioner reports found.
- **Links:** [Home](https://huggingface.co/docs/peft/main/en/developer_guides/lora)
- **Discussion:** [1](https://github.com/huggingface/peft/blob/main/docs/source/package_reference/hotswap.md)

### llama.cpp LoRA adapters (llama-server hot-swap)

**library** · by ggml-org · base model dependent params · memory need unknown · runs on cpu, nvidia, apple, amd · licence: unknown · released 2024-07 · active

- **What it does:** llama.cpp can load several GGUF LoRA adapters (--lora, --lora-scaled), keep them unmerged, and change their scale at runtime; the library API adds and removes adapters on a context without touching model weights. The server completion endpoint takes a per-request lora list of id and scale.
- **Good at:** The practical way to run one small quantized base with swappable adapters on CPU or consumer GPUs.
- **Weak at:** Requests with different LoRA settings are not batched together, so throughput drops. Needs adapters converted to GGUF. I did not read the /lora-adapters endpoint details.
- **Research note (no link, unverified):** No practitioner reports found.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp/tree/master/tools/server) · [Home](https://github.com/ggml-org/llama.cpp/pull/8332)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT

### SGLang multi-LoRA serving

**library** · by SGLang project · base model dependent params · memory need unknown · runs on nvidia · licence: unknown · released unknown · active

- **What it does:** SGLang serves many adapters with a GPU pool of adapter slots (default 8 per batch), a CPU-memory pool, LRU or FIFO eviction, pinning, and runtime /load_lora_adapter and /unload_lora_adapter admin endpoints. Adapter chosen with base-model:adapter-name in the model field.
- **Good at:** Fine control over how many adapters sit on the GPU versus CPU, plus pinned adapters.
- **Weak at:** Dynamic loading needs an admin key or returns 403. Dynamically loaded adapters must fit the startup rank and target modules. Embedding-layer LoRA and unified paging are listed as under development.
- **Research note (no link, unverified):** No practitioner reports found.
- **Links:** [Home](https://docs.sglang.io/advanced_features/lora.html)

### vLLM multi-LoRA serving

**library** · by vLLM project · base model dependent params · memory need unknown · runs on nvidia · licence: unknown · released unknown · active

- **What it does:** vLLM serves a base model plus several LoRA adapters: enable with --enable-lora, register with --lora-modules, and pick an adapter by putting its name in the model field of a request. Optional runtime load and unload endpoints, and resolver plugins that load adapters on demand from a folder or Hugging Face.
- **Good at:** Adapter and base requests run side by side in one server with the usual OpenAI-compatible API.
- **Weak at:** Runtime loading needs VLLM_ALLOW_RUNTIME_LORA_UPDATING and the docs warn it is only for fully trusted environments. The base model must support LoRA in vLLM. Hugging Face resolver is marked not for production. Hardware support beyond what the docs page states was not checked.
- **Research note (no link, unverified):** No practitioner reports found.
- **Links:** [Home](https://docs.vllm.ai/en/latest/features/lora.html)

### X-LoRA and mistral.rs per-request adapters

**library** · by Eric Buehler (xlora, mistral.rs) · base model dependent; xlora examples use a 7B model params · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 (xlora), MIT (mistral.rs) · released 2024-02 · maintained

- **What it does:** X-LoRA mixes several frozen LoRA adapters with a learned gate that scales each adapter per token, dense by default with a sparse top-k option. mistral.rs, a Rust inference engine, lists per-request LoRA selection and X-LoRA mixing as features.
- **Good at:** A way to combine specialist adapters automatically instead of choosing one by hand.
- **Weak at:** xlora examples use Mistral-7B, not sub-4B bases, and pip release was pending. For mistral.rs it is not confirmed how many adapters or whether adapters swap at runtime.
- **Research note (no link, unverified):** No practitioner reports found.
- **Links:** [Repo](https://github.com/EricLBuehler/xlora) · [Paper](https://arxiv.org/abs/2402.07148) · [Home](https://github.com/EricLBuehler/mistral.rs)
- **Popularity:** 7,890 GitHub stars · licence on record: MIT

### LoRAX (LoRA eXchange)

**library** · by Predibase · base model dependent params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released unknown · stale

- **What it does:** Inference server that keeps one base model on the GPU and loads LoRA adapters per request from Hugging Face, Predibase or a local folder, batching requests for different adapters together. OpenAI-compatible API, Docker images and Helm charts.
- **Good at:** Serving many adapters on one base model with adapters swapped between GPU and CPU memory.
- **Weak at:** Needs an Nvidia Ampere-or-newer GPU on Linux. The repository was archived by its owner on 2026-10-12 and is read-only. Release date not shown on the page.
- **Research note (no link, unverified):** No practitioner reports found.
- **Links:** [Repo](https://github.com/predibase/lorax)
- **How it works, from the project's page** (picked by a model, not rewritten): “LoRAX (LoRA eXchange) is a framework that allows users to serve thousands of fine-tuned models on a single GPU, dramatically reducing the cost of serving without compromising on throughput or latency.” [source](https://github.com/predibase/lorax)

### Punica

**library** · by punica-ai · base model dependent params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2023-10 · stale

- **What it does:** Multi-tenant LoRA serving built on a CUDA kernel (SGMV) that batches the LoRA part of requests for different adapters while sharing the base model.
- **Good at:** Early, influential kernel design for batched multi-adapter inference.
- **Weak at:** Repository archived on 2026-08-30 and read-only. Needs CUDA 11.8 or 12.1 and Python 3.10 or 3.11.
- **Research note (no link, unverified):** No practitioner reports found.
- **Links:** [Repo](https://github.com/punica-ai/punica) · [Paper](https://arxiv.org/abs/2310.18547)

### S-LoRA

**library** · by UC Berkeley and Stanford researchers · base model dependent params · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2023-11 · stale

- **What it does:** Research serving system that stores all adapters in main memory, pages the active ones into GPU memory with a shared pool for adapters and KV cache, and batches adapters of different ranks with custom kernels. Includes tensor parallelism and a fair scheduler.
- **Good at:** The reference design for thousands of adapters on one base model.
- **Weak at:** Repository archived on 2024-12-02. Needs a CUDA 11.8 GPU with bfloat16 (T4 not supported) and old PyTorch (1.13 to 2.0.1).
- **Research note (no link, unverified):** No practitioner reports found.
- **Links:** [Repo](https://github.com/S-LoRA/S-LoRA) · [Paper](https://arxiv.org/abs/2311.03285)

## Where to watch

- <https://docs.vllm.ai/en/latest/features/lora.html>
- <https://docs.sglang.io/advanced_features/lora.html>
- <https://github.com/huggingface/peft>
- <https://github.com/sail-sg/lorahub>
