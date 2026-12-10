# KV-cache compression and long-context efficiency (kvpress, SnapKV, StreamingLLM)

*Family: [Runtimes, tooling & serving](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-10*

Shrink or evict the attention key-value cache, or skip attention work, so long contexts fit in limited memory.

**Uses:** longer context on a 16 GB GPU; multi-turn chat with a bounded cache; faster prefill on long prompts; reusing computed context across requests

## State of play

The practical, widely used tool is plain KV-cache quantisation in llama.cpp (cache types such as q8_0 and q4_0) and ExLlama, and users report it conflicts with features such as context shift on some new models. Research methods (SnapKV, H2O, StreamingLLM, KIVI, DuoAttention, MInference) mostly ship as pinned monkey-patches for Llama and Mistral, while NVIDIA's kvpress gathers many of them behind one transformers pipeline. LMCache moves KV between GPU, CPU RAM and disk, and in 2026 Google's TurboQuant sparked a wave of community KV forks and a long llama.cpp request; upstream llama.cpp merged only Hadamard rotation and maintainers argue the options are not yet worth the cost. Open problems are quality on retrieval-heavy tasks, interplay with sliding-window and recurrent architectures, and maintained support for new models.

## What's still missing

No KV-compression method has settled as a trusted default beyond llama.cpp's q8_0 and q4_0 cache types; most research methods are pinned patches for old Llama and Mistral models and have no packaged local runtime.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ExLlama cache quantisation](#exllama-cache-quantisation) | library | 6 GB | ≤16 GB | nvidia | MIT | active |
| [KIVI](#kivi) | library | 16 GB | ≤16 GB | nvidia | MIT | maintained |
| [kvcached](#kvcached) | library | ? | ? | nvidia | Apache-2.0 | maintained |
| [kvpress](#kvpress) | library | 8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [llama.cpp KV-cache quantisation (cache-type-k / cache-type-v)](#llamacpp-kv-cache-quantisation-cache-type-k--cache-type-v) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [LMCache](#lmcache) | library | 8 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [MInference](#minference) | library | 24 GB | 32 GB class | nvidia | MIT | active |
| [TurboQuant and community forks (turboquant_plus)](#turboquant-and-community-forks-turboquant_plus) | library | 2 GB | ≤16 GB | nvidia, amd, apple, cpu | turboquant_plus Apache-2.0; other community ports vary (one is GPL-3.0) | active |
| [DuoAttention](#duoattention) | library | 24 GB | 32 GB class | nvidia | MIT | stale |
| [H2O (Heavy-Hitter Oracle)](#h2o-heavy-hitter-oracle) | library | 16 GB | ≤16 GB | nvidia | no licence file detected | stale |
| [SnapKV](#snapkv) | library | 16 GB | ≤16 GB | nvidia | Apache-2.0 | stale |
| [StreamingLLM (attention sinks)](#streamingllm-attention-sinks) | library | 16 GB | ≤16 GB | nvidia | MIT | stale |

## Entries

### ExLlama cache quantisation

**library** · by community (turboderp) · needs about 6 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2025-04 · active

- **What it does:** ExLlamaV3 supports quantised KV cache from 2 to 8 bits alongside its EXL3 weights.
- **Good at:** Long context on 24 GB-class NVIDIA cards.
- **Weak at:** NVIDIA only; VRAM behaviour has changed between minor releases for some users.
- **What people say:** Users running big MoE models on mixed GPUs track VRAM changes between releases in the project's issues.
- **Links:** [Repo](https://github.com/turboderp-org/exllamav3)
- **Discussion:** [1](https://github.com/turboderp-org/exllamav3/issues/388)
- **Popularity:** 1,900 GitHub stars · licence on record: MIT

### KIVI

**library** · by academic (Rice, Stevens, Meta) · needs about 16 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-02 · maintained

- **What it does:** Tuning-free 2-bit KV quantisation that quantises keys per channel and values per token, with a CUDA implementation and Llama 3 support added in 2025.
- **Good at:** Large memory reduction for the cache with no fine-tuning; later work reuses its key and value asymmetry.
- **Weak at:** Requires building a separate CUDA extension; research code for Llama, Mistral and Falcon families.
- **Research note (no link, unverified):** The community TurboQuant work independently finds that value compression is cheaper than key compression, the same asymmetry KIVI used.
- **Links:** [Repo](https://github.com/jy-yuan/KIVI) · [Paper](https://arxiv.org/abs/2402.02750)
- **Popularity:** 443 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “KIVI is a new plug-and-play 2bit KV cache quantization algorithm without any fine-tuning.” [source](https://github.com/jy-yuan/KIVI)
- **Discussions that name it:** [1](https://github.com/jy-yuan/KIVI/issues/28) · [2](https://github.com/jy-yuan/KIVI/issues/15)

### kvcached

**library** · by ovg-project (community research group) · memory need unknown · runs on nvidia · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** A KV cache manager that allocates cache memory on demand through GPU virtual memory, so several LLM servers can share one GPU. It is a library that plugs into serving engines rather than a model.
- **Good at:** Growing and shrinking KV cache allocation per model on a shared GPU without reserving the full cache up front.
- **Weak at:** Footprint depends on the models served, so no single memory figure applies. Production adoption was not verified.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ovg-project/kvcached) · [Home](https://pypi.org/project/kvcached/)

### kvpress

**library** · by NVIDIA · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-11 · active

- **What it does:** Hugging Face transformers pipeline that applies many KV compression 'presses' (SnapKV, StreamingLLM, Expected Attention, TOVA, PyramidKV, DuoAttention, KVzip and more) during prefill, with an experimental decoding-time press and an evaluation CLI.
- **Good at:** One place to try and compare compression methods on Llama, Mistral, Phi-3, Qwen and Gemma 3.
- **Weak at:** Research-oriented; some presses depend on architecture and do not combine; some need extra memory during prefill; pull requests only on request.
- **What people say:** Its tracker is mostly requests to add more methods (head-specific budgets, CriticalKV) and questions about positional embeddings after compression.
- **Links:** [Repo](https://github.com/NVIDIA/kvpress)
- **Discussion:** [1](https://github.com/NVIDIA/kvpress/issues/16)
- **Popularity:** 1,273 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “KVPress provides a set of "presses" that compress the KV cache during the prefilling-phase.” “By default, KVPress applies compression during the prefilling phase.” [source](https://github.com/NVIDIA/kvpress)

### llama.cpp KV-cache quantisation (cache-type-k / cache-type-v)

**library** · by ggml-org · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024 · active

- **What it does:** llama-server flags --cache-type-k and --cache-type-v store the cache as f16, bf16, q8_0, q4_0, q4_1, iq4_nl, q5_0 or q5_1, plus context shift and slot save and restore.
- **Good at:** Simple, supported everywhere; roughly halves or quarters cache memory at a quality cost chosen by the user.
- **Weak at:** Quantised cache can break context shift or other features on new architectures; the default is full-precision f16.
- **What people say:** A KoboldCpp thread reports Gemma 4 crashing with context shift under a quantised cache while Gemma 3 worked. A maintainer-side view in the TurboQuant thread is that mainline Q4 improved over time and the alternatives were not worth their cost for most users.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp) · [Home](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- **Discussion:** [1](https://github.com/LostRuins/koboldcpp/issues/2088) · [2](https://github.com/ggml-org/llama.cpp/issues/20977)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50337615) · [2](https://news.ycombinator.com/item?id=42892833)

### LMCache

**library** · by LMCache project (community) · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-05 · active

- **What it does:** KV-cache management layer that stores and reuses cache across requests, sessions and engine instances, offloading to CPU memory, local disk or remote stores and supporting non-prefix reuse (CacheBlend).
- **Good at:** Cuts repeated prefill work in multi-turn chat and RAG; cache survives an engine crash when run as a daemon.
- **Weak at:** Aimed at vLLM-style serving rather than single-user local apps.
- **What people say:** One commenter says LMCache, used with sglang or vLLM, helps optimise moving KV cache around, though it still needs an exact token match. Another points to it as the finer-grained option when a backend discards its whole cache.
- **Links:** [Repo](https://github.com/LMCache/LMCache)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48978855) · [2](https://news.ycombinator.com/item?id=48978709)
- **Popularity:** 12,561 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “LMCache is a KV cache management layer for LLM inference.” “Engine-independent deployment: LMCache, as a standalone daemon process, manages KV cache independently from the inference engine process, so that KV cache will not be lost even if the inference engine crashes (i.e., no fate-sharing with engines).” “Persistent, tiered KV cache offloading and reuse: Move KV caches out of GPU memory into a tiered storage hierarchy spanning CPU memory, local storage, and remote backends, enabling reuse across requests, sessions, and engine instances to reduce repeated prefill computation and improve TTFT.” [source](https://github.com/LMCache/LMCache)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50361056)

### MInference

**library** · by Microsoft · needs about 24 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-05 · active

- **What it does:** Dynamic sparse attention that speeds up the prefill of very long prompts; kernels were merged into SGLang and vLLM and it is integrated with Qwen2.5-1M.
- **Good at:** Prefill latency on long prompts rather than memory; works with many decoder LLMs through sparse-head configs.
- **Weak at:** Speed gains are for prefill not decoding; weaker on retrieval-type tasks; out-of-memory errors are possible and tensor-parallel vLLM needs manual patching.
- **Links:** [Repo](https://github.com/microsoft/MInference) · [Paper](https://arxiv.org/abs/2407.02490)
- **Popularity:** 1,231 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/microsoft/MInference/issues/98) · [2](https://github.com/microsoft/MInference/issues/39) · [3](https://github.com/microsoft/MInference/issues/67) · [4](https://github.com/microsoft/MInference/issues/99)

### TurboQuant and community forks (turboquant_plus)

**library** · by Google Research (method); community implementations · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: turboquant_plus Apache-2.0; other community ports vary (one is GPL-3.0) · released 2026-03 · active

- **What it does:** KV-cache compression from Google's ICLR 2026 TurboQuant method; community repos add 2-4 bit cache types to llama.cpp, vLLM and MLX and report that value compression is cheap while key compression drives quality loss.
- **Good at:** Much longer context on Apple silicon and consumer GPUs for users willing to use a fork.
- **Weak at:** Upstream llama.cpp merged only the Hadamard rotation piece; forks add maintenance burden; critics call some implementations slow.
- **What people say:** A long feature thread in LM Studio's tracker asks for it; the llama.cpp request closed with a maintainer-side comment preferring mainline Q4 and pointing to a research thread comparing options.
- **Links:** [Repo](https://github.com/TheTom/turboquant_plus) · [Home](https://research.google/blog/turboquant-redefining-ai-efficiency-with-extreme-compression/)
- **Discussion:** [1](https://github.com/ggml-org/llama.cpp/issues/20977) · [2](https://github.com/lmstudio-ai/lmstudio-bug-tracker/issues/1719)
- **Popularity:** 7,026 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/TheTom/turboquant_plus/issues/23) · [2](https://github.com/TheTom/turboquant_plus/issues/30) · [3](https://github.com/TheTom/turboquant_plus/issues/89)

### DuoAttention

**library** · by MIT Han Lab · needs about 24 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-10 · stale

- **What it does:** Splits attention heads into retrieval heads that keep the full cache and streaming heads that keep only sinks and recent tokens, found by a light optimisation on synthetic data.
- **Good at:** Cuts both decoding memory and latency for long contexts with little reported loss, in the authors' tests.
- **Weak at:** Each new model needs its own head pattern; setup needs specific CUDA, flash-attn and block-sparse versions; demo targets an A100.
- **Links:** [Repo](https://github.com/mit-han-lab/duo-attention) · [Paper](https://arxiv.org/abs/2410.10819)
- **Popularity:** 546 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41849778) · [2](https://github.com/mit-han-lab/duo-attention/issues/30) · [3](https://github.com/mit-han-lab/duo-attention/issues/12)

### H2O (Heavy-Hitter Oracle)

**library** · by academic (Rice, Stanford, others) · needs about 16 GB of memory (estimate) · runs on nvidia · licence: no licence file detected · released 2023-06 · stale

- **What it does:** Evicts KV entries that accumulate little attention, keeping heavy hitters and recent tokens.
- **Good at:** Early influential eviction policy; reused in kvpress-style comparisons.
- **Weak at:** Repo last pushed August 2024 and has no licence.
- **Research note (no link, unverified):** The research read no practitioner thread.
- **Links:** [Repo](https://github.com/FMInference/H2O) · [Paper](https://arxiv.org/abs/2306.14048)
- **Popularity:** 542 GitHub stars
- **Discussions that name it:** [1](https://github.com/FMInference/H2O/issues/20) · [2](https://github.com/FMInference/H2O/issues/24)

### SnapKV

**library** · by FasterDecoding (university researchers) · needs about 16 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2024-03 · stale

- **What it does:** KV compression method that keeps the positions the end of the prompt attends to most; the repo is a monkey-patch for Llama, Mistral and Mixtral.
- **Good at:** Simple prefill-time compression and the base of several later methods.
- **Weak at:** Pinned to transformers 4.37 and flash-attn 2.4; GQA and long-bench reproduction questions on the tracker; last push July 2025.
- **What people say:** Issues ask about group-query attention, positional indexes and failure to run LongBench with newer libraries.
- **Links:** [Repo](https://github.com/FasterDecoding/SnapKV) · [Paper](https://arxiv.org/abs/2404.14469)
- **Discussion:** [1](https://github.com/FasterDecoding/SnapKV/issues/22)
- **Popularity:** 340 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/FasterDecoding/SnapKV/issues/1) · [2](https://github.com/FasterDecoding/SnapKV/issues/13) · [3](https://github.com/FasterDecoding/SnapKV/issues/31) · [4](https://github.com/FasterDecoding/SnapKV/issues/27)

### StreamingLLM (attention sinks)

**library** · by MIT Han Lab · needs about 16 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-09 · stale

- **What it does:** Keeps a few initial 'sink' tokens plus a recent window and drops the middle so models trained with a finite window can stream indefinitely without fine-tuning.
- **Good at:** Endless multi-round chat with bounded memory; the idea was folded into Transformers, TensorRT-LLM and others.
- **Weak at:** Does not extend the context window or give long-term memory; middle content is lost so it is poor for document recall; the repo pins transformers 4.33 and was last pushed July 2024.
- **What people say:** The README FAQ stresses it is not a context extension; threads compare it to Mistral's sliding window and ask about confusing results in the paper.
- **Links:** [Repo](https://github.com/mit-han-lab/streaming-llm) · [Paper](https://arxiv.org/abs/2309.17453)
- **Discussion:** [1](https://github.com/mit-han-lab/streaming-llm/issues/24)
- **Popularity:** 7,272 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Based on the above analysis, we introduce StreamingLLM, an efficient framework that enables LLMs trained with a finite length attention window to generalize to infinite sequence length without any fine-tuning.” [source](https://github.com/mit-han-lab/streaming-llm)
- **When to use it, from the project's page** (picked by a model, not rewritten): “StreamingLLM is optimized for streaming applications, such as multi-round dialogues.” [source](https://github.com/mit-han-lab/streaming-llm)
- **Discussions that name it:** [1](https://github.com/mit-han-lab/streaming-llm/issues/8) · [2](https://github.com/mit-han-lab/streaming-llm/issues/18)

## Where to watch

- NVIDIA/kvpress
- ggml-org/llama.cpp issues on KV cache
- LMCache/LMCache
- mit-han-lab
- r/LocalLLaMA
