# Small coding agents

*Family: [Mid-size single-job LLMs](README.md) · 34 entries · maturity: moving-fast · researched 2026-12-02*

Models and harnesses that read a repository, edit several files, run commands and tests, and iterate until a task is done.

**Uses:** Local Claude-Code-style agents; Cheap sub-agents inside a larger workflow; Offline bug fixing and refactoring

## State of play

A real small-agent tier now exists: Devstral Small 2 (24B) tops what fits in 16 GB at 4-bit, while 3B-active MoE models (Qwen3-Coder-30B-A3B at 3-bit, Mellum2.1, GLM-4.7-Flash REAP, gpt-oss-20b) give fast loops, and 4-9B models (OmniCoder, Qwen3.5-9B, Jan-Code-4B) cover 8 GB cards. Most pain is not intelligence but plumbing: chat templates, tool-call parsing and server updates, visible in the Unsloth threads for Devstral and Qwen3-Coder. Fine-tunes on agent trajectories from stronger models are the dominant recipe. Models like Nemotron 3.5 Lightning (30B) and the full GLM-4.7-Flash need more than 16 GB even at 4-bit and are left out.

## What's still missing

No 16-GB-class dense model that is clearly as capable as the best 30B-A3B MoEs at agentic work; small models still struggle with long tool chains and need harness-specific templates.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [aider](#aider) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Devstral Small 2 (24B)](#devstral-small-2-24b) | neural-model | 15 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Gemma 4 26B-A4B-it (UD-Q4_K_M)](#gemma-4-26b-a4b-it-ud-q4_k_m) | neural-model | 18.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Gemma 4 31B-it (Q4_K_M)](#gemma-4-31b-it-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [GLM-4-32B-0414 (Q4_K_M)](#glm-4-32b-0414-q4_k_m) | neural-model | 21 GB | 32 GB class | nvidia, apple, amd, cpu | MIT | maintained |
| [GLM-4.7-Flash (Q4_K_M)](#glm-47-flash-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | MIT | active |
| [GLM-4.7-Flash REAP 23B-A3B](#glm-47-flash-reap-23b-a3b) | neural-model | 13 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | active |
| [gpt-oss-20b](#gpt-oss-20b) | neural-model | 13 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | maintained |
| [Jan-Code-4B](#jan-code-4b) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | maintained |
| [LFM2.5-8B-A1B](#lfm25-8b-a1b) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, npu | lfm1.0 (Liquid AI open licence; read terms) | active |
| [Mellum2.1 Instruct (12B-A2.5B)](#mellum21-instruct-12b-a25b) | neural-model | 9 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Mellum2.1 Thinking (12B-A2.5B)](#mellum21-thinking-12b-a25b) | neural-model | 9 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Ministral 3 (3B, 8B, 14B Instruct)](#ministral-3-3b-8b-14b-instruct) | neural-model | 9.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [Nemotron-3-Nano-30B-A3B (UD-Q4_K_XL)](#nemotron-3-nano-30b-a3b-ud-q4_k_xl) | neural-model | 24.5 GB | 32 GB class | nvidia, apple, amd, cpu | NVIDIA open model licence | active |
| [OmniCoder-9B](#omnicoder-9b) | neural-model | 6.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [OpenCode](#opencode) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [OpenHands](#openhands) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Qwen Code and Mistral Vibe](#qwen-code-and-mistral-vibe) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 (both) | active |
| [Qwen2.5-Coder-32B-Instruct (Q4_K_M)](#qwen25-coder-32b-instruct-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | maintained |
| [Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)](#qwen3-30b-a3b-instruct-2507-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | maintained |
| [Qwen3-32B (Q4_K_M)](#qwen3-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | maintained |
| [Qwen3-Coder-30B-A3B-Instruct](#qwen3-coder-30b-a3b-instruct) | neural-model | 16 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Qwen3.5-27B (Q4_K_M)](#qwen35-27b-q4_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3.5-35B-A3B (Q4_K_M)](#qwen35-35b-a3b-q4_k_m) | neural-model | 23.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3.5-9B](#qwen35-9b) | neural-model | 7 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [Qwen3.6-27B (Q4_K_M)](#qwen36-27b-q4_k_m) | neural-model | 18.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3.6-35B-A3B (UD-Q4_K_M)](#qwen36-35b-a3b-ud-q4_k_m) | neural-model | 24.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwopus3.5-9B-Coder](#qwopus35-9b-coder) | neural-model | 7 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Seed-OSS-36B-Instruct (Q4_K_M)](#seed-oss-36b-instruct-q4_k_m) | neural-model | 23.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | maintained |
| [SWE-agent and SWE-smith](#swe-agent-and-swe-smith) | library | ? | ? | cpu, nvidia, apple | MIT | maintained |
| [NextCoder (7B, 14B)](#nextcoder-7b-14b) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | stale |
| [OlympicCoder 7B](#olympiccoder-7b) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |
| [SWE-agent-LM-7B](#swe-agent-lm-7b) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |
| [SWE-Dev-7B](#swe-dev-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | stale |

## Entries

### aider

**tool-app** · by Aider-AI · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-05 · maintained

- **What it does:** Terminal pair-programming tool that edits files via diffs and git commits; works with Ollama and llama.cpp servers.
- **Good at:** Mature edit formats designed for models that cannot do tool calling well, which suits small local models.
- **Weak at:** Last repo push seen was May 2026, so slower than newer harnesses.
- **What people say:** Commenters credit aider with defining the coding-agent category, saying it was already capable and close to current tools well before them. One says a local Qwen3 30B model at 4-bit runs competently as an aider-style agent on a 24GB GPU.
- **Links:** [Repo](https://github.com/Aider-AI/aider)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49056998) · [2](https://news.ycombinator.com/item?id=45335454)
- **Popularity:** 50,342 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Aider lets you pair program with LLMs to start a new project or build on your existing codebase.” “Aider automatically commits changes with sensible commit messages.” [source](https://github.com/Aider-AI/aider)
- **Discussions that name it:** [1](https://github.com/Aider-AI/aider/issues/2227) · [2](https://github.com/Aider-AI/aider/issues/172)

### Devstral Small 2 (24B)

**neural-model** · by Mistral AI · 24B params · needs about 15 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** Agentic software-engineering model that explores a repo, edits multiple files and drives tools. The 24B is the largest model in this list that still fits 16 GB, at 4-bit (about 14 GB) with a small context.
- **Good at:** Strong tool-use habits for repo work; works with Mistral Vibe, OpenHands-style harnesses and Claude Code-style front ends over an OpenAI-compatible server.
- **Weak at:** Tight on 16 GB once context grows; early GGUFs had chat-template and looping problems.
- **What people say:** Unsloth's GGUF repo has a long run of template threads: missing system prompt fixed, Jinja errors that crash Kilo Code and similar agents with HTTP 500, and a llama.cpp update that sharply cut looping. A user says BF16 vs Q8 is a tiny difference for coding.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512)
- **Family** (as declared on Hugging Face): quantized from [mistralai/Mistral-Small-3.1-24B-Base-2503](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Base-2503); others here built on it: [Devstral-Small-2-24B-Instruct-2512 (Q8_0)](../agents-safety/local-coding-agent-harnesses-and-chat-template-compatibility-openhands.md#devstral-small-2-24b-instruct-2512-q8_0)
- **Discussion:** [1](https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF/discussions/5) · [2](https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF/discussions/9) · [3](https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF/discussions/10) · [4](https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF/discussions/7)
- **Popularity:** 690 Hugging Face likes · 17,060 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48096318) · [2](https://news.ycombinator.com/item?id=47933754) · [3](https://news.ycombinator.com/item?id=48411059)

### Gemma 4 26B-A4B-it (UD-Q4_K_M)

**neural-model** · by Google · 26B (4B active) params · needs about 18.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** MoE Gemma 4 with about 4B active parameters; UD-Q4_K_M GGUF is 16.9 GB, Q6_K 23.2 GB.
- **Good at:** Fast local agent and chat model that fits 24 GB GPUs.
- **Weak at:** Q4 sits just above 16 GB so it does not fit 16 GB cards.
- **What people say:** Commenters use Gemma 4 26B-A4B as a daily driver on a 16 GB RTX 4080, where its mixture-of-experts speed and a quantized KV cache keep a 32k context usable. On a small RISC-V board, one reports only a few tokens per second, though faster than dense models of the same family, at low power.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-26B-A4B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-26B-A4B](https://huggingface.co/google/gemma-4-26B-A4B); others here built on it: [Gemma-4-26B-A4B-StyleTune-V2](../mid-size-single-job-llms/creative-writing-and-roleplay.md#gemma-4-26b-a4b-styletune-v2), [Gemma-4-26B-A4B sigma-rules (Q4_K_M)](../security-ops/detection-rule-generation-sigma-yara-suricata.md#gemma-4-26b-a4b-sigma-rules-q4_k_m), [Gemma 4 26B-A4B-it (UD-Q4_K_M)](../agents-safety/tool-function-calling-small-llms.md#gemma-4-26b-a4b-it-ud-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50337615) · [2](https://news.ycombinator.com/item?id=49151178)
- **Popularity:** 1,791 Hugging Face likes · 4,009,658 recent downloads · licence on record: apache-2.0

### Gemma 4 31B-it (Q4_K_M)

**neural-model** · by Google · 31B params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Dense 31B instruction model with vision input; Q4_K_M GGUF is 18.3 GB.
- **Good at:** Strong general chat, coding and multilingual work in the 32 GB class.
- **Weak at:** Dense and slower than the 26B-A4B MoE; Q6_K is 25.2 GB.
- **What people say:** Commenters use Gemma 4 31B for chat and coding. One uses the QAT variant daily with opencode and reports much better speed after llama.cpp added MTP support. Other reports are less positive: one finds it slow on an M1 Max laptop, one suspects a chat-template problem, and one says it missed distant objects at lower image resolution, which raised the cost of a camera task.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-31B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-31B](https://huggingface.co/google/gemma-4-31B); others here built on it: [Gemma 4 31B-it (Q4_K_M)](../agents-safety/tool-function-calling-small-llms.md#gemma-4-31b-it-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48560960) · [2](https://news.ycombinator.com/item?id=49100850) · [3](https://news.ycombinator.com/item?id=48727874) · [4](https://news.ycombinator.com/item?id=49527182)
- **Popularity:** 4,430 Hugging Face likes · 5,096,160 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48886223)

### GLM-4-32B-0414 (Q4_K_M)

**neural-model** · by Z.ai (THUDM) · 32B params · needs about 21 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: MIT · released 2025-04 · maintained

- **What it does:** Dense 32B chat and code model; Q4_K_M GGUF is 19.7 GB.
- **Good at:** Code generation and function calling in an MIT licence.
- **Weak at:** Superseded by GLM-4.7 and Qwen3.5 for agent work.
- **What people say:** Users praise its coding and creative writing, and one reports strong meeting-minute summaries in Portuguese. Threads report stray Chinese characters and ask for better multilingual support, and one disputes a SimpleQA score that used retrieval. Users ask for GPTQ or AWQ builds, and replies point to GGUF with llama.cpp and a community GPTQ.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/GLM-4-32B-0414)
- **Discussion:** [1](https://huggingface.co/zai-org/GLM-4-32B-0414/discussions/3) · [2](https://huggingface.co/zai-org/GLM-4-32B-0414/discussions/11) · [3](https://huggingface.co/zai-org/GLM-4-32B-0414/discussions/12) · [4](https://huggingface.co/zai-org/GLM-4-32B-0414/discussions/7)
- **Popularity:** 488 Hugging Face likes · 12,515 recent downloads · licence on record: mit

### GLM-4.7-Flash (Q4_K_M)

**neural-model** · by Z.ai · 30B-A3B params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: MIT · released 2026-01 · active

- **What it does:** MoE coding and agent model; full Q4_K_M GGUF is 18.3 GB (a REAP-pruned 23B build is listed separately).
- **Good at:** Agentic coding and tool use at 3B active parameters.
- **Weak at:** Unpruned weights need more than a 16 GB card.
- **What people say:** One commenter ran their own laptop action tests and found GLM-4.7-Flash scored lowest of three small local models, behind Gemma 4 26B and a 9B Qwen model. Another says it works on their hardware.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/GLM-4.7-Flash)
- **Family** (as declared on Hugging Face): others here built on it: [GLM-4.7-Flash REAP 23B-A3B](../mid-size-single-job-llms/small-coding-agents.md#glm-47-flash-reap-23b-a3b), [GLM-4.7-Flash (Q4_K_M)](../agents-safety/tool-function-calling-small-llms.md#glm-47-flash-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50088324) · [2](https://news.ycombinator.com/item?id=50220064)
- **Popularity:** 1,860 Hugging Face likes · 1,014,305 recent downloads · licence on record: mit

### GLM-4.7-Flash REAP 23B-A3B

**neural-model** · by Cerebras (pruned from Z.ai GLM-4.7-Flash) · 23B (about 3B active) params · needs about 13 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2026-01 · active

- **What it does:** Expert-pruned version of the 30B-A3B GLM-4.7-Flash agent model. The pruning cuts it to 23B so a 4-bit build (about 13-14 GB) fits 16 GB; the unpruned model does not.
- **Good at:** Strong agent behaviour per active parameter and MIT licence.
- **Weak at:** Pruned experts mean some knowledge is dropped; the full GLM-4.7-Flash needs more than 16 GB even at 4-bit.
- **What people say:** The Show HN thread for Sweep lists GLM-4.7-Flash as the other small-model release people are excited about. The Unsloth and Cerebras repos have high download counts.
- **Links:** [Hugging Face](https://huggingface.co/cerebras/GLM-4.7-Flash-REAP-23B-A3B)
- **Family** (as declared on Hugging Face): fine-tuned from [GLM-4.7-Flash (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#glm-47-flash-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46713106)
- **Popularity:** 82 Hugging Face likes · 642 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48764703) · [2](https://news.ycombinator.com/item?id=47676960)

### gpt-oss-20b

**neural-model** · by OpenAI · 21B (3.6B active) params · needs about 13 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** Open-weight MoE reasoning model that ships in MXFP4 so it fits about 13 GB; widely used as a local agent brain in Codex-style and OpenCode-style tools.
- **Good at:** Fast on 16 GB cards, native tool use and adjustable reasoning effort.
- **Weak at:** Not coding-specialised; aging next to the 2026 Qwen3.5 and Mellum2.1 releases.
- **What people say:** Users report it fits on a 16 GB consumer GPU and runs fast there, while on an 8 GB Mac it runs very slowly. One builder runs a fleet of agent characters on it, and another used it as the teacher for distilling a smaller model.
- **Links:** [Hugging Face](https://huggingface.co/openai/gpt-oss-20b)
- **Family** (as declared on Hugging Face): others here built on it: [gpt-oss-safeguard-20b](../agents-safety/safety-and-content-moderation-guards.md#gpt-oss-safeguard-20b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50472778) · [2](https://news.ycombinator.com/item?id=50679137) · [3](https://news.ycombinator.com/item?id=50365849)
- **Popularity:** 5,270 Hugging Face likes · 5,330,788 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50679408)

### Jan-Code-4B

**neural-model** · by Jan (Menlo Research) · 4.4B params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-03 · maintained

- **What it does:** Code-tuned 4B built on Jan-v3-4B, pitched as a practical local coding model and a lightweight worker for agent workflows.
- **Good at:** Q4 GGUF is under 3 GB so it fits phones, 4 GB GPUs and CPU-only laptops.
- **Weak at:** Small model; limited public evidence beyond the card.
- **Research note (no link, unverified):** The only HF thread is a hidden compliance-audit post.
- **Links:** [Hugging Face](https://huggingface.co/janhq/Jan-code-4b)
- **Family** (as declared on Hugging Face): fine-tuned from [janhq/Jan-v3-4B-base-instruct](https://huggingface.co/janhq/Jan-v3-4B-base-instruct)
- **Popularity:** 83 Hugging Face likes · 1,101 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It’s designed to be a practical coding model you can run locally and iterate on quickly—useful for everyday code tasks and as a lightweight “worker” model in agentic workflows.” [source](https://huggingface.co/janhq/Jan-code-4b)

### LFM2.5-8B-A1B

**neural-model** · by Liquid AI · 8.5B (1B active) params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, npu · licence: lfm1.0 (Liquid AI open licence; read terms) · released 2026-05 · active

- **What it does:** Liquid AI's small MoE with about 1B active parameters; community coder and agentic fine-tunes exist.
- **Good at:** Very fast on CPU and phones.
- **Weak at:** Smaller active size than Qwen/Mellum; agent behaviour depends on the community tune you pick.
- **What people say:** Odd output is often blamed on the serving template, and vLLM setups pair it with a qwen3 reasoning parser and an lfm2 tool-call parser. One developer wrote a single-GPU CUDA inference engine for it on an RTX 3060, and another extended its context to 128K. Its license is flagged as restrictive for organisations above a revenue threshold.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-8B-A1B)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2.5-8B-A1B-Base](https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base); superseded by [LFM3 family (1.7B, VL-2B, Audio-2B, Omni-2B)](../ecosystems-hubs-catalogs/ollama-library.md#lfm3-family-17b-vl-2b-audio-2b-omni-2b); others here built on it: [LFM2.5-8B-A1B](../mid-size-single-job-llms/multilingual-small-chat.md#lfm25-8b-a1b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49258097) · [2](https://news.ycombinator.com/item?id=48430101) · [3](https://news.ycombinator.com/item?id=48337105) · [4](https://news.ycombinator.com/item?id=48319375)
- **Popularity:** 809 Hugging Face likes · 18,521 recent downloads · licence on record: other

### Mellum2.1 Instruct (12B-A2.5B)

**neural-model** · by JetBrains · 12.1B (2.5B active) params · needs about 9 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** JetBrains MoE (64 experts, 8 active, 131K context) that answers directly without a visible chain of thought, trained with reinforcement learning inside real repositories with shell and file tools. Meant for fast sub-agents, tool loops and small fixes. Q4_K_M GGUF is about 8 GB; an MTP head is shipped for speculative decoding.
- **Good at:** Fast, cheap agent turns on a single mid-range GPU or Apple laptop; Apache-2.0 with MTP support in llama.cpp.
- **Weak at:** Text only; for hard multi-step tasks JetBrains points to the Thinking variant.
- **What people say:** HF threads praise the speed and ask for MTP weights (delivered as a separate repo). The Mellum2 line is new, so long-run reports are thin.
- **Links:** [Hugging Face](https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [JetBrains/Mellum2-12B-A2.5B-Base](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base)
- **Discussion:** [1](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct/discussions/5) · [2](https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking/discussions/2)
- **Popularity:** 21 Hugging Face likes · 905 recent downloads · licence on record: apache-2.0

### Mellum2.1 Thinking (12B-A2.5B)

**neural-model** · by JetBrains · 12.1B (2.5B active) params · needs about 9 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** The reasoning sibling of Mellum2.1 for complex repository work, running commands and calling tools, trained with RL on sandboxed real repos.
- **Good at:** Better on long, hard agentic tasks than the Instruct model; large GGUF download count shows real local use.
- **Weak at:** Longer outputs; one user reported GPU offload not working on AMD with Vulkan or ROCm and falling back to about 2 tokens per second.
- **What people say:** The AMD report (Oct 2026) is the main complaint; users also thank JetBrains for a consumer-friendly model and ask about image input, which it lacks.
- **Links:** [Hugging Face](https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking)
- **Family** (as declared on Hugging Face): fine-tuned from [JetBrains/Mellum2-12B-A2.5B-Base](https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base)
- **Discussion:** [1](https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking/discussions/3) · [2](https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking/discussions/1)
- **Popularity:** 217 Hugging Face likes · 39,830 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Use it for complex agentic tasks, such as working in a repository, running commands, and calling tools, and for hard non-agentic problems in coding, math, and reasoning.” [source](https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking)

### Ministral 3 (3B, 8B, 14B Instruct)

**neural-model** · by Mistral AI · 3B / 8B / 14B (with vision) params · needs about 9.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** Dense small models from Mistral with image input; the 14B at 4-bit fits in about 9-10 GB, the 8B in about 6 GB, and official GGUFs are shipped. Reasoning variants also exist.
- **Good at:** Permissive licence, official GGUFs, solid tool calling and general coding for the size; multilingual.
- **Weak at:** Not a coding specialist; Devstral and Qwen coders are stronger at long agentic edits.
- **What people say:** HF threads are mostly template fixes (stray think tokens, system-prompt dates), which is the usual early-release plumbing noise; downloads of the 14B are high.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512)
- **Family** (as declared on Hugging Face): quantized from [mistralai/Ministral-3-14B-Base-2512](https://huggingface.co/mistralai/Ministral-3-14B-Base-2512)
- **Discussion:** [1](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512/discussions/8)
- **Popularity:** 350 Hugging Face likes · 236,776 recent downloads · licence on record: apache-2.0

### Nemotron-3-Nano-30B-A3B (UD-Q4_K_XL)

**neural-model** · by NVIDIA · 30B (3B active) params · needs about 24.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: NVIDIA open model licence · released 2025-12 · active

- **What it does:** Hybrid Mamba-Transformer MoE; Unsloth UD-Q4_K_XL GGUF is 22.8 GB, Q4_K_M 24.6 GB, IQ4_XS 18.2 GB.
- **Good at:** Reasoning and agent work with long context at 3B active parameters.
- **Weak at:** Quants are larger than a typical 30B Q4; licence is NVIDIA's own, not Apache.
- **What people say:** Commenters call it a very impressive local model that handles tool calling well and works with llama.cpp and coding front ends such as Roo Code. Another finds it extremely fast on good hardware and quite smart, with long context at reasonable accuracy.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46832562) · [2](https://news.ycombinator.com/item?id=46306133)
- **Popularity:** 832 Hugging Face likes · 493,296 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Nemotron-3-Nano-30B-A3B-BF16 is a large language model (LLM) trained from scratch by NVIDIA, and designed as a unified model for both reasoning and non-reasoning tasks.” [source](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16)

### OmniCoder-9B

**neural-model** · by Tesslate · 9.4B params · needs about 6.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-03 · maintained

- **What it does:** Qwen3.5-9B fine-tuned on about 425K agentic coding trajectories from stronger models, teaching read-before-write habits and tool use.
- **Good at:** Small enough for an 8-12 GB GPU while behaving like a coding agent; Q4 GGUF is about 5 GB.
- **Weak at:** A promised v2 was pulled and never re-uploaded; coding-only; trajectories came from closed models.
- **What people say:** Users on HF say it runs far faster than stock Qwen3.5-9B for them and ask for MTP builds; several threads ask what happened to v2.
- **Links:** [Hugging Face](https://huggingface.co/Tesslate/OmniCoder-9B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Discussion:** [1](https://huggingface.co/Tesslate/OmniCoder-9B/discussions/16) · [2](https://huggingface.co/Tesslate/OmniCoder-9B/discussions/14)
- **Popularity:** 701 Hugging Face likes · 1,132 recent downloads · licence on record: apache-2.0

### OpenCode

**tool-app** · by Anomaly · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-04 · active

- **What it does:** Open-source terminal coding agent with a TUI that supports local OpenAI-compatible servers. Appears in user reports for Qwen3-Coder and Mellum2.1.
- **Good at:** Fast-moving and widely used; one HF user tested a quant refresh with it.
- **Weak at:** Local-model tool-call quirks vary with the server and chat template.
- **What people say:** A user on the Unsloth Qwen3-Coder repo says the refreshed quant seemed fine in OpenCode.
- **Links:** [Repo](https://github.com/anomalyco/opencode)
- **Discussion:** [1](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF/discussions/20)
- **Popularity:** 230,719 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/anomalyco/opencode/issues/59387) · [2](https://github.com/anomalyco/opencode/issues/7410) · [3](https://github.com/anomalyco/opencode/issues/8030) · [4](https://github.com/anomalyco/opencode/issues/631) · [5](https://github.com/anomalyco/opencode/issues/4283)

### OpenHands

**tool-app** · by OpenHands (All Hands AI) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-03 · active

- **What it does:** Open-source coding-agent platform (sandboxed runtime, browser, shell) that can be pointed at any OpenAI-compatible local model.
- **Good at:** Full agent scaffold with a sandbox, widely used for SWE research.
- **Weak at:** Heavy; prompts assume capable models and small models struggle with long tool chains.
- **Research note (no link, unverified):** Its star count (about 95k) shows broad adoption.
- **Links:** [Repo](https://github.com/OpenHands/OpenHands)
- **Popularity:** 94,783 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “It's a developer control center for starting conversations and automating everyday tasks — like generating reports that publish to Slack or automatically decomposing GitHub issues into tasks.” [source](https://github.com/OpenHands/OpenHands)
- **Discussions that name it:** [1](https://github.com/OpenHands/OpenHands/issues/17546)

### Qwen Code and Mistral Vibe

**tool-app** · by Qwen / Mistral AI · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (both) · released 2025-06 · active

- **What it does:** Vendor terminal agents: Qwen Code for the Qwen3-Coder family and Mistral Vibe for Devstral. Both accept any OpenAI-compatible local endpoint.
- **Good at:** Tuned prompts and tool formats for their own models.
- **Weak at:** Prompt templates favour the vendor's model.
- **What people say:** Devstral users in the Unsloth threads connect Mistral Vibe or Claude Code to llama-server and hit the Jinja template errors there.
- **Links:** [Repo](https://github.com/QwenLM/qwen-code)
- **Discussion:** [1](https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF/discussions/9)
- **Popularity:** 31,102 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/QwenLM/qwen-code/pull/8403) · [2](https://github.com/QwenLM/qwen-code/pull/8687) · [3](https://github.com/QwenLM/qwen-code/pull/8332) · [4](https://github.com/QwenLM/qwen-code/pull/9127) · [5](https://github.com/QwenLM/qwen-code/pull/5895)

### Qwen2.5-Coder-32B-Instruct (Q4_K_M)

**neural-model** · by Qwen (Alibaba) · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** Code-specialist dense 32B; Q4_K_M is about 20 GB (files are split on the official GGUF repo).
- **Good at:** Code generation, repair and explanation; still a common 24 GB coding baseline.
- **Weak at:** Older and has no native agent tool training compared with 2026 models.
- **What people say:** One commenter reports it works fine on a simple code-reading prompt at Q4, and another used it as the model behind a small agent-framework project. A CPU-only test found token generation limited by memory bandwidth, and one commenter lists it near the bottom of a coding leaderboard.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Coder-32B](https://huggingface.co/Qwen/Qwen2.5-Coder-32B); others here built on it: [SWE-agent-LM-32B (Q4, approx)](../agents-safety/local-coding-agent-harnesses-and-chat-template-compatibility-openhands.md#swe-agent-lm-32b-q4-approx), [ChiseLLM-32B (Q4_K_M)](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#chisellm-32b-q4_k_m), [OlympicCoder-32B (Q4_K_M)](../mid-size-single-job-llms/competitive-programming-reasoners-14b-and-under-rl-trained.md#olympiccoder-32b-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44176505) · [2](https://news.ycombinator.com/item?id=44049332) · [3](https://news.ycombinator.com/item?id=42981916) · [4](https://news.ycombinator.com/item?id=43604919)
- **Popularity:** 2,209 Hugging Face likes · 413,782 recent downloads · licence on record: apache-2.0

### Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)

**neural-model** · by Qwen (Alibaba) · 30B (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** Non-thinking MoE instruct model; Q4_K_M GGUF is 18.6 GB.
- **Good at:** Fast general and coding chat; the long-standing default 24 GB MoE.
- **Weak at:** Older than the Qwen3.5/3.6 lines.
- **What people say:** Commenters report it runs fast on consumer hardware, including a 24 GB GPU and a 16 GB mini PC at reduced quantisation. Quality reports are mixed: one found the Q4 quant not great for coding, while another says it is fast enough for coding work and a third finds a Q3 quant surprisingly sharp.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507)
- **Family** (as declared on Hugging Face): others here built on it: [Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)](../documents-text/summarization.md#qwen3-30b-a3b-instruct-2507-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48566516) · [2](https://news.ycombinator.com/item?id=47370701) · [3](https://news.ycombinator.com/item?id=46537097) · [4](https://news.ycombinator.com/item?id=46526698) · [5](https://news.ycombinator.com/item?id=46522661)
- **Popularity:** 847 Hugging Face likes · 716,047 recent downloads · licence on record: apache-2.0

### Qwen3-32B (Q4_K_M)

**neural-model** · by Qwen (Alibaba) · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** Dense 32B with switchable thinking mode; Q4_K_M GGUF is 19.8 GB.
- **Good at:** Reliable general reasoning and coding baseline at 24 GB.
- **Weak at:** Dense and slower than A3B MoE; older than Qwen3.5.
- **What people say:** One thread asks whether vLLM can load Qwen3 GGUF files and reports a validation error that the GGUF architecture is not supported in that vLLM version. The thread has no confirmed fix.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-32B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-32B](../general-purpose-local-llms/general-purpose-32-gb-class-llms-20-36b-quantized-to-fit-24-28-gb.md#qwen3-32b)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3-32B-GGUF/discussions/3)
- **Popularity:** 80 Hugging Face likes · 123,282 recent downloads · licence on record: apache-2.0

### Qwen3-Coder-30B-A3B-Instruct

**neural-model** · by Qwen (Alibaba) · 30.5B (3.3B active) params · needs about 16 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Mixture-of-experts coder with a purpose-built function-call format for Qwen Code and Cline-style agents; only about 3B parameters active so it is fast. Fits 16 GB only at 3-bit or with CPU expert offload. Note: Q4_K_M is about 18 GB; fitting 16 GB needs a 3-bit quant or offloading some experts to system RAM.
- **Good at:** Fast agent loops and long contexts on one consumer GPU; widely used with OpenCode and Qwen Code.
- **Weak at:** 3-bit quants lose some accuracy; tool-call parsing differs by server and needed repeated template fixes.
- **What people say:** A 50-comment thread on the Unsloth GGUF repo covers the August 2025 tool-calling fix; later a user said a 2026 quant refresh behaved worse than the old one. Others report the 3-bit build running great on a 16 GB card.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct)
- **Family** (as declared on Hugging Face): others here built on it: [Qwen3-Coder-30B-A3B-Instruct (Q4_K_M)](../agents-safety/tool-function-calling-small-llms.md#qwen3-coder-30b-a3b-instruct-q4_k_m)
- **Discussion:** [1](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF/discussions/10) · [2](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF/discussions/21) · [3](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF/discussions/19)
- **Popularity:** 1,353 Hugging Face likes · 1,914,214 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49918498) · [2](https://news.ycombinator.com/item?id=50178271)

### Qwen3.5-27B (Q4_K_M)

**neural-model** · by Qwen (Alibaba) · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Dense 27B multimodal-capable chat and coding model with tool calling; Q4_K_M GGUF is 16.7 GB before context.
- **Good at:** General agentic coding, tool use, long documents, runs on a 24 GB GPU with a modest context.
- **Weak at:** Dense, so slower per token than the A3B MoE siblings; Q6_K (22.5 GB) needs a 32 GB machine.
- **What people say:** One commenter has used it as a solid chat model since it came out, though the dense 27B is slow for agentic work on an M1 Max because prompt prefill becomes the bottleneck. Another says they have used the full-precision version in internal products for a long time and found its output quality stable.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-27B)
- **Family** (as declared on Hugging Face): superseded by [Qwen3.6-27B (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#qwen36-27b-q4_k_m); others here built on it: [Huihui-Qwen3.5-27B-abliterated (Q4_K_M)](../mid-size-single-job-llms/abliterated-uncensored-builds.md#huihui-qwen35-27b-abliterated-q4_k_m), [Qwen3.5-27B (Q4_K_M)](../long-tail-domains/legal-text-models.md#qwen35-27b-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50789820) · [2](https://news.ycombinator.com/item?id=50755787)
- **Popularity:** 1,089 Hugging Face likes · 1,378,321 recent downloads · licence on record: apache-2.0

### Qwen3.5-35B-A3B (Q4_K_M)

**neural-model** · by Qwen (Alibaba) · 35B (3B active) params · needs about 23.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** MoE with about 3B active parameters; Q4_K_M GGUF is 22.0 GB.
- **Good at:** Fast token generation for its size, good for agent loops on a 32 GB Mac.
- **Weak at:** All 35B weights must fit in memory even though few are active; tight on 24 GB GPUs without offload.
- **What people say:** One commenter finds it fast and reliable for routine copy-and-paste style coding tasks, and suggests it could be a good base for a fine-tune.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-35B-A3B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-35B-A3B-Base](https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base); superseded by [Qwen3.6 (35B-A3B)](../ecosystems-hubs-catalogs/ollama-library.md#qwen36-35b-a3b); others here built on it: [Qwen3.5-35B-A3B (Q4_K_M)](../long-tail-domains/book-and-long-document-summarisation.md#qwen35-35b-a3b-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49483277)
- **Popularity:** 1,553 Hugging Face likes · 856,544 recent downloads · licence on record: apache-2.0

### Qwen3.5-9B

**neural-model** · by Qwen (Alibaba) · 9.7B params · needs about 7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** General multimodal model with thinking mode that many people use directly as a local coding agent because it is the best all-rounder in its size class.
- **Good at:** Reliable tool calling and long context in about 6 GB at Q4; the base for several specialist fine-tunes (OmniCoder, Estragon, Qwopus).
- **Weak at:** Quantization can break the thinking-close behavior; needs different sampling settings for code and math.
- **What people say:** HF threads cover MTP speculative decoding that nearly doubled serving throughput, benchmark of Q4_K_M on an Intel iGPU laptop, and a claim that standard 4-bit breaks thinking closure on coding tasks.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-9B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-9B-Base](https://huggingface.co/Qwen/Qwen3.5-9B-Base); others here built on it: [scadcoder-qwen3.5-9b](../long-tail-domains/text-to-cad.md#scadcoder-qwen35-9b), [Estragon-9B](../mid-size-single-job-llms/engine-verified-language-coders.md#estragon-9b), [CaptchaKraken v1.2](../security-ops/captcha-and-visual-challenge-solving-threat-model-beside-bot-defence.md#captchakraken-v12), [Clairic-flash](../documents-text/receipt-and-invoice-extraction-to-json.md#clairic-flash), [Cloudflare Clef Flash (9B)](../agents-safety/decision-pick-one-of-n-encoders.md#cloudflare-clef-flash-9b), [Lumine 2](../robotics-games-simulation/game-playing-and-npc-agents.md#lumine-2) and 10 more
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3.5-9B/discussions/80) · [2](https://huggingface.co/Qwen/Qwen3.5-9B/discussions/77) · [3](https://huggingface.co/Qwen/Qwen3.5-9B/discussions/78)
- **Popularity:** 2,390 Hugging Face likes · 5,354,462 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50604696) · [2](https://news.ycombinator.com/item?id=50514378) · [3](https://news.ycombinator.com/item?id=50443570)

### Qwen3.6-27B (Q4_K_M)

**neural-model** · by Qwen (Alibaba) · 27B params · needs about 18.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Newer dense 27B in the Qwen3.6 line; Q4_K_M GGUF is 16.8 GB, with an MTP variant for speculative decoding.
- **Good at:** Agentic coding and reasoning at 24 GB, successor to Qwen3.5-27B.
- **Weak at:** Same dense-speed tradeoff; context memory adds 1-3 GB.
- **What people say:** Commenters report that Qwen3.6-27B slows on long contexts but speeds up on code when n-gram speculation is enabled. One says the successor Qwen3.8-27B is a large step up and good enough to be a daily driver, while another doubts that 3.6 can replace a hosted model for them.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.6-27B)
- **Family** (as declared on Hugging Face): superseded by [Qwen3.8-27B](../mid-size-single-job-llms/mid-size-vision-language-models.md#qwen38-27b); others here built on it: [1-bit Bonsai (1.7B / 4B / 8B / 27B)](../tiny-tinyml-on-device/1-bit-ternary-llms.md#1-bit-bonsai-17b--4b--8b--27b), [Qwen3.6-27B (Q4_K_M)](../agents-safety/tool-function-calling-small-llms.md#qwen36-27b-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50134730) · [2](https://news.ycombinator.com/item?id=49902883) · [3](https://news.ycombinator.com/item?id=49898703)
- **Popularity:** 2,343 Hugging Face likes · 2,050,140 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50337717)

### Qwen3.6-35B-A3B (UD-Q4_K_M)

**neural-model** · by Qwen (Alibaba) · 35B (3B active) params · needs about 24.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** MoE in the Qwen3.6 line; the Unsloth MTP GGUF Q4 is 22.7 GB.
- **Good at:** Coding agents and long tool loops with speculative-decoding speedups.
- **Weak at:** Needs about 24-25 GB with context; IQ4_XS (18.2 GB) is the squeeze option for 24 GB cards.
- **What people say:** Commenters report that Qwen3.6-35B-A3B runs at a good speed on modest hardware, including a 48 GB MacBook, a 16 GB laptop GPU and an 8 GB desktop GPU with ample system RAM. One uses it for speaker attribution and grammar in an audiobook narration app, and another says speculative decoding makes it very fast on Apple silicon.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.6-35B-A3B)
- **Family** (as declared on Hugging Face): others here built on it: [MemT-1.0 (Nano, Flash, Pro; and Strata GGUF)](../agents-safety/memory-extraction-and-query-expansion.md#memt-10-nano-flash-pro-and-strata-gguf), [Huihui-Qwen3.6-35B-A3B-abliterated (MTP GGUF)](../mid-size-single-job-llms/abliterated-uncensored-builds.md#huihui-qwen36-35b-a3b-abliterated-mtp-gguf), [Fine-tuned small grammar LLMs (LFM2-700M, SmolLM2-135M, Qwen3.5-0.8B proofreaders, Qwen3.6 grammar distill)](../documents-text/spelling-and-grammar-checking.md#fine-tuned-small-grammar-llms-lfm2-700m-smollm2-135m-qwen35-08b-proofreaders-qwen36-grammar-distill), [Qwen3.6-35B-A3B (UD-Q4_K_M)](../agents-safety/tool-function-calling-small-llms.md#qwen36-35b-a3b-ud-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50783297) · [2](https://news.ycombinator.com/item?id=50757521) · [3](https://news.ycombinator.com/item?id=50635894) · [4](https://news.ycombinator.com/item?id=50604786)
- **Popularity:** 3,182 Hugging Face likes · 2,994,542 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50589356)

### Qwopus3.5-9B-Coder

**neural-model** · by community (Jackrong) · 9.7B params · needs about 7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** Community Qwen3.5-9B derivative tuned for agentic coding, tool calling and reasoning, with MTP and Flash GGUF variants.
- **Good at:** Popular local build aimed at 16 GB machines at 8-bit.
- **Weak at:** Single-author fine-tune; distillation sources are not independently verified.
- **Research note (no link, unverified):** High like counts on its GGUF repos suggest wide local use.
- **Links:** [Hugging Face](https://huggingface.co/Jackrong/Qwopus3.5-9B-Coder)
- **Family** (as declared on Hugging Face): adapter on [Jackrong/Qwopus3.5-9B-v3.5](https://huggingface.co/Jackrong/Qwopus3.5-9B-v3.5)
- **Popularity:** 47 Hugging Face likes · 304 recent downloads · licence on record: apache-2.0

### Seed-OSS-36B-Instruct (Q4_K_M)

**neural-model** · by ByteDance Seed · 36B params · needs about 23.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** Dense 36B instruct model with a configurable thinking budget; Q4_K_M GGUF is 21.8 GB.
- **Good at:** Long-context reasoning and coding with a controllable reasoning length.
- **Weak at:** Largest dense model in this band; leaves little room on 24 GB GPUs.
- **What people say:** Users ask why the chat template mixes Chinese and English comments and whether a line is intended, and replies say it is intentional. A vLLM startup error about a missing kernel operator is reported, and a workaround removes an environment variable. Others ask about the training lineage, and a reply says the instruct model was trained on the base model.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct)
- **Discussion:** [1](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/discussions/8) · [2](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/discussions/17) · [3](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/discussions/4) · [4](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/discussions/27)
- **Popularity:** 506 Hugging Face likes · 51,085 recent downloads · licence on record: apache-2.0

### SWE-agent and SWE-smith

**library** · by SWE-bench team (Princeton, Stanford) · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2024-04 · maintained

- **What it does:** SWE-agent is a minimal issue-fixing agent; SWE-smith generates training trajectories to fine-tune small models like SWE-agent-LM.
- **Good at:** Cleanest route to train your own small agent model.
- **Weak at:** Research-oriented; setup needs Docker.
- **Links:** [Repo](https://github.com/SWE-agent/SWE-agent)
- **Popularity:** 20,912 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/SWE-agent/SWE-agent/pull/17) · [2](https://github.com/SWE-agent/SWE-agent/issues/66) · [3](https://github.com/SWE-agent/SWE-agent/pull/1132) · [4](https://github.com/SWE-agent/SWE-agent/issues/717) · [5](https://github.com/SWE-agent/SWE-agent/issues/669)

### NextCoder (7B, 14B)

**neural-model** · by Microsoft · 7.6B / 14.8B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-05 · stale

- **What it does:** Qwen2.5-Coder fine-tunes trained with a selective-editing method so they follow code-edit instructions (fix, refactor, change this function) more faithfully.
- **Good at:** Instruction-driven code edits; MIT licence; GGUF builds exist.
- **Weak at:** Little community discussion; trailing the Qwen3-era coders; no agent-harness tuning.
- **What people say:** Almost no threads beyond a video walkthrough; adoption looks light.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/NextCoder-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder-7B-Instruct](../documents-text/table-question-answering-legacy.md#qwen25-coder-7b-instruct)
- **Discussion:** [1](https://huggingface.co/microsoft/NextCoder-7B/discussions/4)
- **Popularity:** 39 Hugging Face likes · 2,471 recent downloads · licence on record: mit

### OlympicCoder 7B

**neural-model** · by Hugging Face (Open-R1) · 7.6B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-03 · stale

- **What it does:** Reasoning model fine-tuned on competitive-programming traces (C++ and Python) as part of the Open-R1 project.
- **Good at:** Contest-style algorithm problems with long visible reasoning.
- **Weak at:** Tends to overthink, sometimes skips the opening think tag, and is not tuned for repo edits.
- **What people say:** HF threads report it overthinking, spending ~10k tokens debugging two JS functions, and a load crash for one user.
- **Links:** [Hugging Face](https://huggingface.co/open-r1/OlympicCoder-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder-7B-Instruct](../documents-text/table-question-answering-legacy.md#qwen25-coder-7b-instruct)
- **Discussion:** [1](https://huggingface.co/open-r1/OlympicCoder-7B/discussions/3) · [2](https://huggingface.co/open-r1/OlympicCoder-7B/discussions/2)
- **Popularity:** 185 Hugging Face likes · 638 recent downloads · licence on record: apache-2.0

### SWE-agent-LM-7B

**neural-model** · by SWE-bench / Princeton-Stanford · 7.6B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-07 · stale

- **What it does:** Qwen2.5-Coder-7B-Instruct fine-tuned on about 5K SWE-agent trajectories from the SWE-smith dataset; fully open (model, data, toolkit).
- **Good at:** Reproducible small SWE-agent baseline and a template for training your own.
- **Weak at:** Superseded by 2026 agent models; mostly of research interest now.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/SWE-bench/SWE-agent-LM-7B) · [Repo](https://github.com/SWE-bench/SWE-smith) · [Paper](https://arxiv.org/abs/2504.21798)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder-7B-Instruct](../documents-text/table-question-answering-legacy.md#qwen25-coder-7b-instruct)
- **Popularity:** 840 GitHub stars · 8 Hugging Face likes · 2,532 recent downloads · licence on record: apache-2.0

### SWE-Dev-7B

**neural-model** · by Z.ai (THUDM) · 7.6B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-04 · stale

- **What it does:** Qwen2.5-Coder-7B-Instruct fine-tuned on the SWE-Dev training set to act as a software-engineering agent; community GGUFs exist.
- **Good at:** Early small SWE model.
- **Weak at:** Older; superseded.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/SWE-Dev-7B) · [Repo](https://github.com/THUDM/SWE-Dev) · [Paper](https://arxiv.org/abs/2506.07636)
- **Popularity:** 69 GitHub stars · 7 Hugging Face likes · 1,982 recent downloads · licence on record: mit

## Where to watch

- JetBrains, Qwen, Mistral, Tesslate, Liquid AI and Cerebras orgs on Hugging Face
- Unsloth GGUF repo discussions (best source of template and tool-call bugs)
- r/LocalLLaMA
- SWE-bench and SWE-smith repos
- OpenCode, OpenHands, aider, Qwen Code and Mistral Vibe issue trackers
- Qwen3-Coder-Next sits above this band (80B-class) but its Heretic and abliterated GGUFs are popular
