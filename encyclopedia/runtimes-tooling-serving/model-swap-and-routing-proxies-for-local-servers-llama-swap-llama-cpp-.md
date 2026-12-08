# Model-swap and routing proxies for local servers (llama-swap, llama.cpp router mode)

*Family: [Runtimes, tooling & serving](README.md) · 5 entries · maturity: moving-fast · researched 2026-12-02*

Sit in front of one or more local inference servers and load, unload or route to the right model per request so many models share limited VRAM.

**Uses:** one endpoint for many local models on one GPU; idle auto-unload to free VRAM; mix llama.cpp, vLLM, image and speech backends behind one API; failover between local and cloud

## State of play

llama-swap is a single Go binary with one YAML file that starts and stops upstream servers on demand and can sit in front of llama.cpp, vLLM, stable-diffusion.cpp, audio.cpp and ComfyUI. llama.cpp's own llama-server gained router mode (a models directory or INI preset, a cap on loaded models and an optional memory margin that evicts least-recently-used models). A commenter in an NVIDIA forum thread says llama-swap is still more flexible if you launch other backends. A newer feature request tracked in llama-swap asks for memory-constrained scheduling with per-model RAM declarations. Open problems are scheduling by real memory budget, multi-GPU placement, and reload latency when workloads alternate.

## What's still missing

No proxy yet schedules models by real VRAM and RAM budget across several GPUs out of the box; llama-swap has the feature under discussion and llama.cpp only offers a simple memory margin.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Lemonade server router features](#lemonade-server-router-features) | tool-app | 2 GB | ≤16 GB | cpu, nvidia, amd, apple, npu | Apache-2.0 | active |
| [LiteLLM proxy](#litellm-proxy) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT-style open core with a separate enterprise directory (GitHub metadata reports the licence as unrecognised; read the repo licence file) | active |
| [llama-swap](#llama-swap) | tool-app | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [llama.cpp router mode (llama-server)](#llamacpp-router-mode-llama-server) | library | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Olla](#olla) | tool-app | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |

## Entries

### Lemonade server router features

**tool-app** · by Lemonade SDK · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, npu · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** Model aliases and active-standby failover, several modalities served simultaneously, and an experimental option to offload to OpenAI-compatible cloud providers alongside local models.
- **Good at:** Routing across NPU, GPU and CPU engines on AMD hardware.
- **Weak at:** Cloud offload is experimental and many backends are marked experimental.
- **What people say:** Users have reported global timeout settings only taking effect after a service restart.
- **Links:** [Repo](https://github.com/lemonade-sdk/lemonade)
- **Discussion:** [1](https://github.com/lemonade-sdk/lemonade/issues/1364)
- **Popularity:** 6,324 GitHub stars · licence on record: Apache-2.0

### LiteLLM proxy

**tool-app** · by BerriAI · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT-style open core with a separate enterprise directory (GitHub metadata reports the licence as unrecognised; read the repo licence file) · released 2023-07 · active

- **What it does:** AI gateway that exposes 100+ providers, including local OpenAI-compatible servers, behind one OpenAI-format API with keys, budgets and routing.
- **Good at:** Routing and auth across local and cloud backends; mature ecosystem.
- **Weak at:** Does not load or unload models itself, so it pairs with llama-swap or router mode rather than replacing them.
- **Research note (no link, unverified):** I did not read a practitioner thread in this pass; it is a gateway, not a swapper.
- **Links:** [Repo](https://github.com/BerriAI/litellm)
- **Popularity:** 64,374 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “LiteLLM is an open source AI Gateway that gives you a single, unified interface to call 100+ LLM providers — OpenAI, Anthropic, Gemini, Bedrock, Azure, and more — using the OpenAI format.” [source](https://github.com/BerriAI/litellm)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50147059) · [2](https://news.ycombinator.com/item?id=48509102) · [3](https://news.ycombinator.com/item?id=48839884)

### llama-swap

**tool-app** · by community (Benson Wong, mostlygeek) · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-10 · active

- **What it does:** Single Go binary proxy with a YAML config that starts the right upstream server when a request names a model and stops it when idle; has a web UI with playground, logs and metrics, profiles, a matrix DSL for concurrent models and OpenAI and Anthropic style endpoints.
- **Good at:** Mixes any OpenAI-compatible backend (llama.cpp, vLLM, image and audio servers) behind one endpoint; per-model process isolation; hot config reload.
- **Weak at:** Only one model runs at a time unless you build a matrix or groups config; users find the combination rules daunting and have asked for memory-aware scheduling; container networking has caveats (loopback binding, nginx buffering).
- **What people say:** Home tinkerers say it replaced juggling many llama.cpp command lines. A feature thread asks for per-model RAM declarations because hand-written groups are only close enough, and Unraid users report a hot-reload tip and a Home Assistant port confusion (use the proxy port with the /v1 path).
- **Links:** [Repo](https://github.com/mostlygeek/llama-swap)
- **Discussion:** [1](https://github.com/mostlygeek/llama-swap/issues/1004) · [2](https://forums.unraid.net/topic/197997-support-llama-swap-hot-model-swapping-for-llamacpp/) · [3](https://forums.developer.nvidia.com/t/new-router-mode-in-llama-cpp/354815)
- **Popularity:** 6,374 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50400728) · [2](https://news.ycombinator.com/item?id=50450362) · [3](https://news.ycombinator.com/item?id=50429655)

### llama.cpp router mode (llama-server)

**library** · by ggml-org · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025 · active

- **What it does:** llama-server can start with no model, read a models directory or INI preset, load models on request and unload least-recently-used ones; flags cap the number of resident models (default four) and optionally keep a memory margin free.
- **Good at:** Zero extra dependencies; one binary and one config for a single-user setup.
- **Weak at:** Only works with llama.cpp itself so it cannot front vLLM or SGLang; one write-up rates it experimental and says alternating requests trigger a reload each time.
- **What people say:** In the NVIDIA forum thread a commenter says llama-swap is still more flexible but router mode is good enough when you do not need other backends. One Unraid user said they switched to router mode instead.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp) · [Home](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)
- **Discussion:** [1](https://forums.developer.nvidia.com/t/new-router-mode-in-llama-cpp/354815) · [2](https://dev.to/rosgluk/llama-server-router-mode-dynamic-model-switching-without-restarts-1h0j) · [3](https://forums.unraid.net/topic/197997-support-llama-swap-hot-model-swapping-for-llamacpp/)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49270183) · [2](https://news.ycombinator.com/item?id=47629095) · [3](https://news.ycombinator.com/item?id=47790090) · [4](https://news.ycombinator.com/item?id=48972755) · [5](https://news.ycombinator.com/item?id=47790442)

### Olla

**tool-app** · by community (thushan) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** Lightweight proxy and load balancer for LLM back ends with routing and automatic failover across several local servers.
- **Good at:** Spreading load across several LAN inference boxes.
- **Weak at:** Small project; not a model loader.
- **Research note (no link, unverified):** No practitioner thread read in this pass.
- **Links:** [Repo](https://github.com/thushan/olla)
- **Popularity:** 349 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Olla is a high-performance, low-overhead, low-latency proxy and load balancer for managing LLM infrastructure.” “Olla provides model discovery and unified model catalogues within each provider, enabling seamless routing to available models on compatible endpoints.” [source](https://github.com/thushan/olla)

## Where to watch

- mostlygeek/llama-swap releases
- ggml-org/llama.cpp tools/server
- r/LocalLLaMA
- forums.unraid.net llama-swap thread
