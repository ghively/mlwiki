# Long-context specialists

*Family: [Mid-size single-job LLMs](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-02*

Models built or extended to read very long inputs (hundreds of thousands to millions of tokens) with a memory footprint that grows slowly, using hybrid state-space layers, linear attention or rope stretching.

**Uses:** Whole-book or whole-repo question answering; Long document summarisation; RAG over big retrieved context; Long agent sessions

## State of play

Two routes coexist: classic transformers stretched with YaRN and continued pretraining (Qwen2.5-1M, NVIDIA UltraLong), and new architectures that keep per-token memory small (Qwen3.5 Gated DeltaNet hybrids, AI21 Jamba2, IBM Granite 4.0-H, Falcon-H1, RWKV-7). In 2026 most community 1M-context claims are Qwen3.5-9B finetunes with YaRN switched on by default. The weights are rarely the constraint: at hundreds of thousands of tokens the KV cache dominates, so people lean on KV-cache quantisation and flash attention in llama.cpp. Practitioners also report that long context is not long output: models lose structure when asked to write a whole book. Open problems are honest long-context accuracy at 16 GB, tool support in the weirder hybrid architectures, and verifying vendor claims.

## What's still missing

No independent, practitioner-run test that shows how accurately any of these models actually reads 500K+ tokens at 16 GB; most evidence is vendor claims and individual anecdotes. The 1M-context 9B finetunes are mostly distilled from closed-model traces with disputed gains, and the biggest hybrids (Jamba2-Mini 52B, Nemotron 3 Nano class) do not fit 16 GB.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AI21-Jamba2-3B](#ai21-jamba2-3b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple, phone, amd | Apache-2.0 | active |
| [EKA-1](#eka-1) | neural-model | 15 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Falcon-H1 (0.5B to 7B instruct)](#falcon-h1-05b-to-7b-instruct) | neural-model | 4.5 GB | ≤16 GB | cpu, nvidia, apple, amd | Falcon-LLM licence (custom) | active |
| [Granite-4.0-H-Tiny (and Micro, 1B)](#granite-40-h-tiny-and-micro-1b) | neural-model | 4.5 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [llama.cpp long-context controls (YaRN, KV-cache quantisation, flash attention)](#llamacpp-long-context-controls-yarn-kv-cache-quantisation-flash-attention) | library | <1 MB | ≤16 GB | cpu, nvidia, amd, apple, phone | MIT | active |
| [Nemotron-3-Nano-30B-A3B (UD-Q4_K_XL)](#nemotron-3-nano-30b-a3b-ud-q4_k_xl) | neural-model | 24.5 GB | 32 GB class | nvidia, apple, amd, cpu | NVIDIA open model licence | active |
| [NVIDIA-Nemotron-Nano-9B-v2](#nvidia-nemotron-nano-9b-v2) | neural-model | 5.8 GB | ≤16 GB | cpu, nvidia, amd, apple | NVIDIA Open Model License (listed as "other" on the card) | active |
| [Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)](#qwen3-30b-a3b-instruct-2507-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3.5-9B](#qwen35-9b) | neural-model | 5.7 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [Qwythos-9B (Claude-Mythos-5-1M)](#qwythos-9b-claude-mythos-5-1m) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [RWKV7-G1k-1.5B](#rwkv7-g1k-15b) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [Seed-OSS-36B-Instruct (Q4_K_M)](#seed-oss-36b-instruct-q4_k_m) | neural-model | 23.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | maintained |
| [Llama-3.1-Nemotron-8B-UltraLong (1M / 2M / 4M)](#llama-31-nemotron-8b-ultralong-1m--2m--4m) | neural-model | 5 GB | ≤16 GB | nvidia, cpu, apple, amd | CC-BY-NC-4.0 (non-commercial) | stale |
| [LongWriter-glm4-9b](#longwriter-glm4-9b) | neural-model | 6.5 GB | ≤16 GB | cpu, nvidia, apple, amd | see upstream GLM-4 card (not shown on the quant card) | stale |
| [Qwen2.5-7B/14B-Instruct-1M](#qwen25-7b14b-instruct-1m) | neural-model | 5 GB | ≤16 GB | nvidia, cpu, apple, amd | Apache-2.0 | stale |

## Entries

### AI21-Jamba2-3B

**neural-model** · by AI21 Labs · 3B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, amd · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Hybrid SSM-Transformer (Mamba plus attention) with a 256K context window, aimed at grounded, instruction-faithful answers on edge devices. The larger Jamba2-Mini (52B total, 12B active) is too big for 16 GB.
- **Good at:** Memory-efficient long documents, RAG and instruction following at 3B.
- **Weak at:** Hybrid architecture needs recent runtimes; narrow community testing so far.
- **Research note (no link, unverified):** Only one 'installation video' discussion exists; vendor claims have not been independently probed in threads read.
- **Links:** [Hugging Face](https://huggingface.co/ai21labs/AI21-Jamba2-3B)
- **Popularity:** 53 Hugging Face likes · 4,002 recent downloads · licence on record: apache-2.0

### EKA-1

**neural-model** · by Soket Labs · 26.3B total, 3.6B active per token params · needs about 15 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A text model for maths, code and reasoning, designed to stay efficient over long inputs (up to about 64K tokens). It mixes Mamba-2 state-space layers, sparse mixture-of-experts layers and attention.
- **Good at:** Efficient handling of long contexts, with speed advantages that grow as the input gets longer. Its tokenizer suits morphologically rich Indian and other Global South languages.
- **Weak at:** The reinforcement learning phase is not yet done. Native vLLM support is still in progress, so it needs a patch to run there. Quantized it still needs a fair amount of memory for its size.
- **What people say:** Users ask for a GGUF build for Ollama or LM Studio and for API access, and the authors say both are coming. One thread asks for independent benchmarking, and the authors say they will add it.
- **Links:** [Hugging Face](https://huggingface.co/soketlabs/EKA-1)
- **Discussion:** [1](https://huggingface.co/soketlabs/EKA-1/discussions/1) · [2](https://huggingface.co/soketlabs/EKA-1/discussions/2) · [3](https://huggingface.co/soketlabs/EKA-1/discussions/4)

### Falcon-H1 (0.5B to 7B instruct)

**neural-model** · by TII (Falcon) · 0.09B to 34B; 7B instruct covered params · needs about 4.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Falcon-LLM licence (custom) · released 2025-07 · active

- **What it does:** Parallel hybrid of transformer attention and Mamba layers across many sizes, down to a 90M 'Tiny' model, with a tokenizer that is efficient for Arabic and 18 languages listed on the card.
- **Good at:** Small-footprint long-sequence inference and Arabic text.
- **Weak at:** Custom licence rather than Apache; fewer fine-tunes than Qwen or Gemma.
- **What people say:** A user benchmarking on an L4 GPU reports that the hybrid keeps memory and latency growth in check as context rises and shares a vLLM config tip, and that its Arabic token count is about a quarter of the Mamba-only sibling's.
- **Links:** [Hugging Face](https://huggingface.co/tiiuae/Falcon-H1-7B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [tiiuae/Falcon-H1-7B-Base](https://huggingface.co/tiiuae/Falcon-H1-7B-Base)
- **Discussion:** [1](https://huggingface.co/tiiuae/Falcon-H1-7B-Instruct/discussions/4)
- **Popularity:** 36 Hugging Face likes · 9,059 recent downloads · licence on record: other

### Granite-4.0-H-Tiny (and Micro, 1B)

**neural-model** · by IBM · 7B total MoE (about 1B active); also 3B micro and 1B params · needs about 4.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Hybrid Mamba-2 / transformer long-context instruct models with strong tool calling, 12 listed languages and a default system prompt baked into the template.
- **Good at:** Fast, low-memory local assistant for tools and structured tasks; users run it on laptops.
- **Weak at:** Answers can be long and verbose for simple tool use, per users; 4-bit loading on 8 GB GPUs was reported slow.
- **What people say:** A reviewer using it in medicine and general work likes it, and another runs it on a 24 GB M4 MacBook Air for robot commands but wants shorter answers. IBM staff replied in the thread.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-4.0-h-tiny)
- **Discussion:** [1](https://huggingface.co/ibm-granite/granite-4.0-h-tiny/discussions/2)
- **Popularity:** 219 Hugging Face likes · 43,104 recent downloads · licence on record: apache-2.0

### llama.cpp long-context controls (YaRN, KV-cache quantisation, flash attention)

**library** · by ggml-org · needs about <1 MB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: MIT · released 2023 · active

- **What it does:** The runtime knobs that make 128K to 1M windows practical on small hardware: rope scaling (YaRN) for stretched models, q8_0/q4_0 KV cache types and flash attention.
- **Good at:** Cutting KV memory so a 9B hybrid can run a very long window on a consumer card.
- **Weak at:** Aggressive KV quantisation plus very long context triggered loops and context-checkpoint problems in at least one user report.
- **What people say:** Users routinely run 180k windows with q4_0 KV and flash attention, and the 3060 diffusion benchmark thread also used q4_0 KV; the Qwythos loop report shows the trade-off.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp)
- **Discussion:** [1](https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M/discussions/17) · [2](https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-3B/discussions/4)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47487181)

### Nemotron-3-Nano-30B-A3B (UD-Q4_K_XL)

**neural-model** · by NVIDIA · 30B (3B active) params · needs about 24.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: NVIDIA open model licence · released 2025-12 · active

- **What it does:** Hybrid Mamba MoE designed for long context; UD-Q4_K_XL GGUF is 22.8 GB.
- **Good at:** Long context with low KV growth from Mamba layers.
- **Weak at:** Larger quant footprint than comparable MoEs.
- **What people say:** Commenters call it a very impressive local model that handles tool calling well and works with llama.cpp and coding front ends such as Roo Code. Another finds it extremely fast on good hardware and quite smart, with long context at reasonable accuracy.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46832562) · [2](https://news.ycombinator.com/item?id=46306133)
- **Popularity:** 832 Hugging Face likes · 493,296 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Nemotron-3-Nano-30B-A3B-BF16 is a large language model (LLM) trained from scratch by NVIDIA, and designed as a unified model for both reasoning and non-reasoning tasks.” [source](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16)

### NVIDIA-Nemotron-Nano-9B-v2

**neural-model** · by NVIDIA · 8.9B (Mamba-Transformer hybrid) params · needs about 5.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: NVIDIA Open Model License (listed as "other" on the card) · released 2025-08 · active

- **What it does:** Hybrid Mamba-2/attention 9B reasoning chat model from NVIDIA with a long context window (the card describes up to 128K); BF16, FP8 and NVFP4 builds and community GGUFs exist, plus a Japanese variant.
- **Good at:** Long inputs at a small KV-cache cost because most layers are state-space; toggleable reasoning; English plus several European languages and Japanese.
- **Weak at:** Needs hybrid-model support in the runtime (custom code in transformers; llama.cpp support depends on build); licence is NVIDIA-specific rather than Apache.
- **Research note (no link, unverified):** Very high download count (millions) on the Hub shows heavy pipeline and quant use; the bartowski GGUF has tens of thousands of downloads.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2) · [Paper](https://arxiv.org/abs/2508.14444) · [Home](https://huggingface.co/bartowski/nvidia_NVIDIA-Nemotron-Nano-9B-v2-GGUF)
- **Family** (as declared on Hugging Face): fine-tuned from [nvidia/NVIDIA-Nemotron-Nano-12B-v2](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-12B-v2); others here built on it: [NVIDIA Nemotron-3 Nano 4B](../agents-safety/tool-function-calling-small-llms.md#nvidia-nemotron-3-nano-4b), [NVIDIA-Nemotron-Nano-9B-v2-Japanese](../mid-size-single-job-llms/multilingual-small-chat.md#nvidia-nemotron-nano-9b-v2-japanese)
- **Popularity:** 527 Hugging Face likes · 298,585 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “NVIDIA-Nemotron-Nano-9B-v2 is a large language model (LLM) trained from scratch by NVIDIA, and designed as a unified model for both reasoning and non-reasoning tasks.” [source](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2)

### Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)

**neural-model** · by Qwen (Alibaba) · 30B (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** MoE with 262k-token native context; Q4_K_M GGUF is 18.6 GB.
- **Good at:** Long documents at fast speed.
- **Weak at:** Real context past 32k needs several extra GB for KV cache.
- **What people say:** Commenters report it runs fast on consumer hardware, including a 24 GB GPU and a 16 GB mini PC at reduced quantisation. Quality reports are mixed: one found the Q4 quant not great for coding, while another says it is fast enough for coding work and a third finds a Q3 quant surprisingly sharp.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507)
- **Family** (as declared on Hugging Face): others here built on it: [Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)](../documents-text/summarization.md#qwen3-30b-a3b-instruct-2507-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48566516) · [2](https://news.ycombinator.com/item?id=47370701) · [3](https://news.ycombinator.com/item?id=46537097) · [4](https://news.ycombinator.com/item?id=46526698) · [5](https://news.ycombinator.com/item?id=46522661)
- **Popularity:** 847 Hugging Face likes · 716,047 recent downloads · licence on record: apache-2.0

### Qwen3.5-9B

**neural-model** · by Alibaba Qwen · 9B params · needs about 5.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Hybrid model (three Gated DeltaNet layers per one gated-attention layer) with a vision encoder, 262,144-token native context extensible to about 1,010,000 tokens, multi-token prediction, 201 languages.
- **Good at:** Long context at small memory, general chat, tool use and vision in one 5.7 GB Q4_K_M file.
- **Weak at:** Thinking mode can spend large token budgets; long-context quality beyond the native 262K depends on YaRN settings and runtime support.
- **What people say:** Its 1M-context YaRN recipe is copied by many community finetunes (Qwythos and several uncensored builds ship with 1M configs), which shows it is the default 9B base for long-context hobby builds.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-9B) · [Home](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-9B-Base](https://huggingface.co/Qwen/Qwen3.5-9B-Base); others here built on it: [scadcoder-qwen3.5-9b](../long-tail-domains/text-to-cad.md#scadcoder-qwen35-9b), [Estragon-9B](../mid-size-single-job-llms/engine-verified-language-coders.md#estragon-9b), [CaptchaKraken v1.2](../security-ops/captcha-and-visual-challenge-solving-threat-model-beside-bot-defence.md#captchakraken-v12), [Clairic-flash](../documents-text/receipt-and-invoice-extraction-to-json.md#clairic-flash), [Cloudflare Clef Flash (9B)](../agents-safety/decision-pick-one-of-n-encoders.md#cloudflare-clef-flash-9b), [Lumine 2](../robotics-games-simulation/game-playing-and-npc-agents.md#lumine-2) and 10 more
- **Discussion:** [1](https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M/discussions/17)
- **Popularity:** 2,390 Hugging Face likes · 5,354,462 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50604696) · [2](https://news.ycombinator.com/item?id=50514378) · [3](https://news.ycombinator.com/item?id=50493666) · [4](https://news.ycombinator.com/item?id=50443570)

### Qwythos-9B (Claude-Mythos-5-1M)

**neural-model** · by Empero · 9B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** A full finetune of an uncensored Qwen3.5-9B base on traces from closed Claude models, with YaRN enabled by default for a 1,048,576-token window and native function calling.
- **Good at:** Small reasoning-and-tools model with a 1M window; popular as a Raspberry-Pi-class agent brain per one user.
- **Weak at:** Its headline gains over the base were disputed; users report loops at very long context.
- **What people say:** One user could not reproduce the card's improvement and measured the base ahead on a quick math run; the author replied the card used chain-of-thought evals. Another reports loops and context-checkpoint thrash at 180k with q4_0 KV cache, and another calls the training data 'misleading'.
- **Links:** [Hugging Face](https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Discussion:** [1](https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M/discussions/15) · [2](https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M/discussions/17) · [3](https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M/discussions/16)
- **Popularity:** 1,012 Hugging Face likes · 2,565 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49600153) · [2](https://news.ycombinator.com/item?id=48768291)

### RWKV7-G1k-1.5B

**neural-model** · by RWKV (community, Linux Foundation project) · 1.5B (also 13.3B G1m) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Constant-state recurrent language model (no growing KV cache) covering 12 languages. The 13.3B G1m sibling is configured for 65,536 tokens, needs a CUDA GPU of compute 8.0 or newer and bf16 weights (about 27 GB), so it is out of scope.
- **Good at:** Memory that does not grow with sequence length; tiny deployments.
- **Weak at:** Custom runtime stack (pinned Transformers fork, FlashRWKV2); small model size limits quality.
- **Research note (no link, unverified):** The README itself warns not to use stock Transformers or older rwkv7 runtimes.
- **Links:** [Hugging Face](https://huggingface.co/RWKV/RWKV7-G1k-1.5B-20260930)
- **Popularity:** 7 Hugging Face likes · 623 recent downloads · licence on record: apache-2.0

### Seed-OSS-36B-Instruct (Q4_K_M)

**neural-model** · by ByteDance Seed · 36B params · needs about 23.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** Dense 36B model advertised with very long native context; Q4_K_M GGUF is 21.8 GB.
- **Good at:** Long-context reasoning with a thinking budget.
- **Weak at:** Leaves little room for KV cache on 24 GB.
- **What people say:** Users ask why the chat template mixes Chinese and English comments and whether a line is intended, and replies say it is intentional. A vLLM startup error about a missing kernel operator is reported, and a workaround removes an environment variable. Others ask about the training lineage, and a reply says the instruct model was trained on the base model.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct)
- **Discussion:** [1](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/discussions/8) · [2](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/discussions/17) · [3](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/discussions/4) · [4](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/discussions/27)
- **Popularity:** 506 Hugging Face likes · 51,085 recent downloads · licence on record: apache-2.0

### Llama-3.1-Nemotron-8B-UltraLong (1M / 2M / 4M)

**neural-model** · by NVIDIA · 8B params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu, apple, amd · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-04 · stale

- **What it does:** Llama-3.1-8B-Instruct extended by continued pretraining on about 1B tokens and instruction tuning to context windows of 1M, 2M or 4M tokens.
- **Good at:** Research-grade ultra-long context in an 8B body.
- **Weak at:** Non-commercial licence; at millions of tokens the KV cache needs far more than 16 GB; limited community activity.
- **Research note (no link, unverified):** Mentioned mainly in surveys of long-context models.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Llama-3.1-Nemotron-8B-UltraLong-1M-Instruct)
- **Popularity:** 61 Hugging Face likes · 3,262 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce Nemotron-UltraLong-8B, a series of ultra-long context language models designed to process extensive sequences of text (up to 1M, 2M, and 4M tokens) while maintaining competitive performance on standard benchmarks.” “Built on the Llama-3.1, UltraLong-8B leverages a systematic training recipe that combines efficient continued pretraining with instruction tuning to enhance long-context understanding and instruction-following capabilities.” [source](https://huggingface.co/nvidia/Llama-3.1-Nemotron-8B-UltraLong-1M-Instruct)

### LongWriter-glm4-9b

**neural-model** · by THUDM (Tsinghua / Zhipu) · 9B params · needs about 6.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: see upstream GLM-4 card (not shown on the quant card) · released 2024-08 · stale

- **What it does:** A GLM-4-9B variant trained on the LongWriter-6k dataset to produce very long single-pass outputs (thousands of words), not just read long inputs.
- **Good at:** Long single-shot drafts such as reports and chapters.
- **Weak at:** Dated; modern hybrids read longer; abliterated community GGUFs exist.
- **Research note (no link, unverified):** Its main trace today is quantised and abliterated community uploads.
- **Links:** [Hugging Face](https://huggingface.co/QuantFactory/LongWriter-glm4-9b-GGUF) · [Paper](https://arxiv.org/abs/2408.07055)
- **Popularity:** 10 Hugging Face likes · 3,846 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “LongWriter-glm4-9b is trained based on glm-4-9b, and is capable of generating 10,000+ words at once.” [source](https://huggingface.co/QuantFactory/LongWriter-glm4-9b-GGUF)

### Qwen2.5-7B/14B-Instruct-1M

**neural-model** · by Alibaba Qwen · 7.6B / 14B params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu, apple, amd · licence: Apache-2.0 · released 2025-01 · stale

- **What it does:** Qwen2.5 extended to a 1,010,000-token context with sparse attention and length extrapolation in a custom vLLM; generation is capped at 8,192 tokens. Without the custom stack accuracy can degrade beyond about 262K.
- **Good at:** A well-documented ultra-long recipe with a technical report.
- **Weak at:** Needs the vendor's vLLM branch for the full range; community reports it stopped working on vLLM versions after 0.8.5; weights are small but long contexts need far more memory than 16 GB.
- **What people say:** One user finds the 14B 'quite good' but it never built a coherent book chapter past about 15k tokens of generation. Others rate it above R1-distill 14B/32B, and one thread reports breakage on newer vLLM.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M) · [Paper](https://huggingface.co/papers/2501.15383)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-14B](https://huggingface.co/Qwen/Qwen2.5-14B)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M/discussions/6) · [2](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M/discussions/5) · [3](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M/discussions/13)
- **Popularity:** 341 Hugging Face likes · 37,553 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “You can also use the previous framework that supports Qwen2.5 for inference, but accuracy degradation may occur for sequences exceeding 262,144 tokens.” [source](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M)

## Where to watch

- huggingface.co/Qwen
- huggingface.co/ai21labs
- huggingface.co/ibm-granite
- huggingface.co/tiiuae
- huggingface.co/RWKV
- github.com/ggml-org/llama.cpp
- r/LocalLLaMA
- arxiv: long-context hybrid and linear-attention papers
