# Fill-in-the-middle code completion

*Family: [Mid-size single-job LLMs](README.md) · 20 entries · maturity: mature · researched 2026-12-02*

Completes code at the cursor using both the text before and after it, so inline suggestions fit the surrounding code.

**Uses:** Editor tab-completion in VS Code, Vim/Neovim and JetBrains; Offline or private completion on a laptop; Completion fine-tuned on a private codebase

## State of play

Local FIM is settled technology: llama.cpp ships one-flag presets (1.5B, 3B, 7B and 30B-A3B) built on Qwen2.5-Coder and Qwen3-Coder, and llama.vim and llama.vscode are the reference clients. The community default is still Qwen2.5-Coder, with Seed-Coder-8B-Base and JetBrains Mellum-4b-base as the open alternatives. General chat models are not trained for FIM; maintainers said so in the Qwen3 era and the answer was to wait for a Coder release. Mellum2 (12B MoE) is an agentic assistant family, not a FIM model, so it does not belong in this list. The action in 2026 moved to next-edit models, which predict whole rewritten blocks from recent edits and sit on top of or beside FIM.

## What's still missing

No small (under 8B) FIM model from the Qwen3 or Qwen3.5 generation; no recent small FIM models with an open training-data recipe beyond Seed-Coder and Mellum; local Continue-style autocomplete setup is still fiddly.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Continue (autocomplete)](#continue-autocomplete) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [CUDA-Autocomplete](#cuda-autocomplete) | neural-model | 5.5 GB | ≤16 GB | nvidia, cpu, apple, amd | NVIDIA Open Model Licence (base: Apache-2.0) | active |
| [JetBrains bundled local completion models](#jetbrains-bundled-local-completion-models) | neural-model | 0.5 GB | ≤16 GB | cpu, apple, nvidia, amd | bundled with JetBrains IDEs; weights not published separately | active |
| [llama.vim](#llamavim) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [llama.vscode](#llamavscode) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Mellum-4b-base](#mellum-4b-base) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [minuet-ai.nvim](#minuet-ainvim) | tool-app | ? | ? | cpu, nvidia, amd, apple | GPL-3.0 | active |
| [Qwen2.5-Coder 1.5B (base)](#qwen25-coder-15b-base) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | maintained |
| [Qwen2.5-Coder 3B (base)](#qwen25-coder-3b-base) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | qwen-research (non-commercial research licence) | maintained |
| [Qwen2.5-Coder 7B (base)](#qwen25-coder-7b-base) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Qwen2.5-Coder-32B (Q4_K_M)](#qwen25-coder-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | maintained |
| [Qwen3-Coder-30B-A3B-Instruct](#qwen3-coder-30b-a3b-instruct) | neural-model | 16 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Seed-Coder-8B-Base](#seed-coder-8b-base) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [Tabby](#tabby) | tool-app | ? | ? | cpu, nvidia, amd, apple | mixed open-source terms (see repo LICENSE; GitHub shows no single SPDX id) | maintained |
| [Tree-sitter plus language servers](#tree-sitter-plus-language-servers) | classical-method | ? | ? | cpu, mcu | MIT (tree-sitter) | active |
| [CodeGemma 2B](#codegemma-2b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Gemma terms of use | stale |
| [Codestral 22B v0.1](#codestral-22b-v01) | neural-model | 13.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Mistral Non-Production Licence (non-commercial; research and testing only) | stale |
| [DeepSeek-Coder 1.3B base](#deepseek-coder-13b-base) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | DeepSeek model licence (custom) | superseded |
| [DeepSeek-Coder-V2-Lite (Base and Instruct)](#deepseek-coder-v2-lite-base-and-instruct) | neural-model | 10 GB | ≤16 GB | cpu, nvidia, amd, apple | DeepSeek Model Licence (commercial use allowed, with use restrictions) | superseded |
| [StarCoder2 3B / 7B](#starcoder2-3b--7b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, amd, apple | bigcode-openrail-m | stale |

## Entries

### Continue (autocomplete)

**tool-app** · by Continue · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-05 · active

- **What it does:** Open-source IDE extension for VS Code and JetBrains that can use a local Ollama or llama.cpp model for tab autocomplete.
- **Good at:** Broad editor support and many model back ends.
- **Weak at:** Autocomplete quality and setup polish have been uneven for local models.
- **What people say:** A Hacker News commenter says using Qwen 2.5 Coder for autocomplete with Continue was 'a mess' in both JetBrains and VS Code.
- **Links:** [Repo](https://github.com/continuedev/continue)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46713106)
- **Popularity:** 36,610 GitHub stars · licence on record: Apache-2.0

### CUDA-Autocomplete

**neural-model** · by NVIDIA · 7.6B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, cpu, apple, amd · licence: NVIDIA Open Model Licence (base: Apache-2.0) · released 2026-06 · active

- **What it does:** Qwen2.5-Coder-7B fine-tuned for CUDA, taking a prefix and suffix and producing several lines. Built for NVIDIA's Nsight Copilot extension in VS Code and Cursor.
- **Good at:** Domain specialist for CUDA kernels and GPU code completion.
- **Weak at:** Narrow domain; licence is NVIDIA's own, not Apache.
- **Research note (no link, unverified):** Very little community discussion yet; it is mostly seen as the model behind Nsight Copilot.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/CUDA-Autocomplete)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder 7B (base)](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#qwen25-coder-7b-base)
- **Popularity:** 19 Hugging Face likes · 2,652 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model is intended to be used for code completion in the Nsight Copilot extension for VSCode / Cursor.” [source](https://huggingface.co/nvidia/CUDA-Autocomplete)

### JetBrains bundled local completion models

**neural-model** · by JetBrains · 0.1B-0.4B params · needs about 0.5 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: bundled with JetBrains IDEs; weights not published separately · released unknown · active

- **What it does:** Tiny full-line completion models that JetBrains IDEs download and run locally for inline suggestions.
- **Good at:** Very low latency and memory use; works on CPU inside the IDE without any server.
- **Weak at:** Not downloadable as standalone weights in the places found; cannot be reused in other editors.
- **What people say:** A JetBrains staff reply on HF states the local in-IDE models are around 100-400M parameters, far smaller than Mellum-4b.
- **Links:** [Home](https://www.jetbrains.com/ai-assistant/)
- **Discussion:** [1](https://huggingface.co/JetBrains/Mellum-4b-base/discussions/9)

### llama.vim

**tool-app** · by ggml-org (llama.cpp) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-10 · active

- **What it does:** Vim/Neovim plugin that talks to a local llama.cpp server for FIM completions, with context reuse and speculative suggestion caching. Ships VRAM-based model presets (1.5B, 3B, 7B, 30B).
- **Good at:** The reference local FIM client: simple, fast and tuned together with the llama.cpp server.
- **Weak at:** Needs a running llama-server; editor support is limited to Vim and Neovim.
- **What people say:** On Hacker News a user says they run it with Qwen3 Coder as long as infill is supported. Its issue tracker shows complaints such as GPU staying busy outside insert mode and suggestions overlapping existing text.
- **Links:** [Hugging Face](https://huggingface.co/collections/ggml-org/llamavim-6720fece33898ac10544ecf9) · [Repo](https://github.com/ggml-org/llama.vim)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46713106)
- **Popularity:** 2,210 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46716481) · [2](https://news.ycombinator.com/item?id=48092563)

### llama.vscode

**tool-app** · by ggml-org (llama.cpp) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-12 · active

- **What it does:** VS Code extension for local FIM completion, chat and agent features on top of llama.cpp.
- **Good at:** Same tuned FIM backend as llama.vim for VS Code users.
- **Weak at:** Users report confusion about when completions fire: it triggers on edits, not on cursor moves, and a status-bar toggle can silently disable it.
- **What people say:** Issue #8 shows a user getting almost no auto-suggestions until maintainers explained triggering and the 'Auto' setting. Issue #55 records the maintainer saying general Qwen3 models are not meant for FIM and a Coder release is needed.
- **Links:** [Repo](https://github.com/ggml-org/llama.vscode)
- **Discussion:** [1](https://github.com/ggml-org/llama.vscode/issues/8) · [2](https://github.com/ggml-org/llama.vscode/issues/55)
- **Popularity:** 1,565 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44693651)

### Mellum-4b-base

**neural-model** · by JetBrains · 4.0B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** JetBrains' first open code-completion model: a 4B LLaMA-style base trained on about 4T tokens with an 8K context, with Python and Kotlin fine-tunes alongside.
- **Good at:** Purpose-built for code completion with open weights, GGUF builds and a permissive licence.
- **Weak at:** Not what JetBrains IDEs ship for local completion; context is short at 8K; the later Mellum2 family moved to agentic assistants instead of FIM.
- **What people say:** On HF a user asked why it runs so much slower in Ollama than the local model inside IntelliJ; JetBrains replied the bundled local models are a different, much smaller 100-400M family. Another thread asked for VS Code support, which JetBrains said was coming.
- **Links:** [Hugging Face](https://huggingface.co/JetBrains/Mellum-4b-base)
- **Discussion:** [1](https://huggingface.co/JetBrains/Mellum-4b-base/discussions/9) · [2](https://huggingface.co/JetBrains/Mellum-4b-base/discussions/7)
- **Popularity:** 459 Hugging Face likes · 1,611 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Mellum-4b-base is JetBrains' first open-source large language model (LLM) optimized for code-related tasks.” [source](https://huggingface.co/JetBrains/Mellum-4b-base)

### minuet-ai.nvim

**tool-app** · by community (milanglacier) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 · released 2024 · active

- **What it does:** Neovim plugin that offers as-you-type completion from many LLM back ends, including local servers that support FIM.
- **Good at:** Works with the blink/nvim-cmp ecosystem and many providers.
- **Weak at:** GPL licence; quality depends entirely on the model you point it at.
- **Research note (no link, unverified):** Popularity (about 1.5k stars) suggests it is a common Neovim choice.
- **Links:** [Repo](https://github.com/milanglacier/minuet-ai.nvim)
- **Popularity:** 1,468 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/milanglacier/minuet-ai.nvim/issues/70) · [2](https://github.com/milanglacier/minuet-ai.nvim/issues/6)

### Qwen2.5-Coder 1.5B (base)

**neural-model** · by Qwen (Alibaba) · 1.5B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** Base code model trained with fill-in-the-middle tokens. llama.cpp ships a one-flag preset for it, so it is the default pick for editors on small GPUs or laptops.
- **Good at:** Fast, low-latency single-line and short-block completion on 8 GB cards, Apple laptops and even CPU.
- **Weak at:** Weaker on long multi-line blocks and unusual languages; a 2024 model with no newer small FIM successor from Qwen.
- **What people say:** The llama.vim README recommends the 1.5B preset for machines with under 8 GB VRAM. One HF thread reports that an independent EvalPlus run came in well below what the paper claims, so treat vendor quality claims with care.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B) · [Repo](https://github.com/QwenLM/Qwen2.5-Coder) · [Paper](https://arxiv.org/abs/2409.12186)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-1.5B](https://huggingface.co/Qwen/Qwen2.5-1.5B)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/discussions/9)
- **Popularity:** 16,877 GitHub stars · 130 Hugging Face likes · 399,158 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50072570) · [2](https://news.ycombinator.com/item?id=49569521) · [3](https://news.ycombinator.com/item?id=47633504)

### Qwen2.5-Coder 3B (base)

**neural-model** · by Qwen (Alibaba) · 3.1B params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: qwen-research (non-commercial research licence) · released 2024-11 · maintained

- **What it does:** The middle size of the Qwen2.5-Coder base family, used as the FIM model for 8-16 GB GPUs.
- **Good at:** Noticeably better multi-line completions than 1.5B while still real-time on a mid GPU.
- **Weak at:** Licence differs from its siblings: it is the research licence, not Apache, so it is a trap for commercial tools.
- **What people say:** Practitioners use the 3B as a local autocomplete model, and one describes it as a good compromise for that job in a Continue setup on an Ollama server. In one tester's bug-fixing check it fixed far more bugs than a newer MoE model they tried.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Coder-3B) · [Repo](https://github.com/QwenLM/Qwen2.5-Coder)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-3B](https://huggingface.co/Qwen/Qwen2.5-3B); others here built on it: [VeriReason (1.5B, 3B, 7B)](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#verireason-15b-3b-7b), [VibeThinker-3B](../mid-size-single-job-llms/competitive-programming-reasoners-14b-and-under-rl-trained.md#vibethinker-3b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45773720) · [2](https://news.ycombinator.com/item?id=48330346) · [3](https://news.ycombinator.com/item?id=47633504)
- **Popularity:** 16,877 GitHub stars · 78 Hugging Face likes · 17,918 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48646102)

### Qwen2.5-Coder 7B (base)

**neural-model** · by Qwen (Alibaba) · 7.6B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-09 · maintained

- **What it does:** The 7B base model that most local FIM setups treat as the quality default; llama.cpp has a built-in preset for it.
- **Good at:** Best completion quality of the small FIM family that still fits a 16 GB GPU or an Apple laptop with spare memory.
- **Weak at:** Slower per keystroke than 1.5B/3B and wants a GPU or a fast Apple chip for real-time use.
- **What people say:** Recommended in the llama.vim README for cards with more than 16 GB. In a llama.vscode issue a user reports Qwen 2.5 Coder works fine for FIM while general Qwen3 models only think and produce nothing; the maintainer replied that Qwen3 chat models are not meant for FIM.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Coder-7B) · [Repo](https://github.com/QwenLM/Qwen2.5-Coder)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-7B](https://huggingface.co/Qwen/Qwen2.5-7B); others here built on it: [WhiteRabbitNeo V3-7B (now DeepHat-V1-7B)](../security-ops/security-domain-and-offensive-security-llms.md#whiterabbitneo-v3-7b-now-deephat-v1-7b), [Qwen2.5-Coder-7B-Instruct](../documents-text/table-question-answering-legacy.md#qwen25-coder-7b-instruct), [CUDA-Autocomplete](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#cuda-autocomplete), [sweep-next-edit v2 7B](../mid-size-single-job-llms/next-edit-prediction.md#sweep-next-edit-v2-7b)
- **Discussion:** [1](https://github.com/ggml-org/llama.vscode/issues/55)
- **Popularity:** 16,877 GitHub stars · 197 Hugging Face likes · 312,846 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49482849) · [2](https://news.ycombinator.com/item?id=48544634) · [3](https://github.com/QwenLM/Qwen3-Coder/issues/180)

### Qwen2.5-Coder-32B (Q4_K_M)

**neural-model** · by Qwen (Alibaba) · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2024-11 · maintained

- **What it does:** FIM-trained 32B coder; use the base or instruct variant with FIM tokens; Q4_K_M is about 20 GB.
- **Good at:** Highest-quality local FIM completion in the Qwen2.5-Coder family.
- **Weak at:** Too slow and large for keystroke-latency completion on most machines.
- **What people say:** One commenter got useful assisted coding from it in 2024 and says it beat writing every line by hand, though they would no longer bother with it given newer models.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Coder-32B](https://huggingface.co/Qwen/Qwen2.5-Coder-32B); others here built on it: [SWE-agent-LM-32B (Q4, approx)](../agents-safety/local-coding-agent-harnesses-and-chat-template-compatibility-openhands.md#swe-agent-lm-32b-q4-approx), [ChiseLLM-32B (Q4_K_M)](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#chisellm-32b-q4_k_m), [OlympicCoder-32B (Q4_K_M)](../mid-size-single-job-llms/competitive-programming-reasoners-14b-and-under-rl-trained.md#olympiccoder-32b-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50804915)
- **Popularity:** 2,209 Hugging Face likes · 413,782 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47433484) · [2](https://news.ycombinator.com/item?id=47165459)

### Qwen3-Coder-30B-A3B-Instruct

**neural-model** · by Qwen (Alibaba) · 30.5B (3.3B active) params · needs about 16 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Mixture-of-experts coder with few active parameters. llama.cpp has a FIM preset for it, and it also doubles as an agent model (see Small coding agents). Only fits 16 GB at 3-bit quantization or with experts offloaded to system RAM. Note: Q4_K_M is about 18 GB; fitting 16 GB needs a 3-bit quant or offloading some experts to system RAM.
- **Good at:** High-quality FIM and agent use at small-model speed because only about 3B parameters run per token.
- **Weak at:** The smallest GGUFs are 3-bit (about 13 GB), which costs some accuracy; not a laptop-class FIM model like the 1.5B.
- **What people say:** Users on 16 GB cards report the UD-IQ3_XXS build works very well with a quantized KV cache and long context, and one reports it is surprisingly usable on an old 8 GB Tesla P4 with lots of system RAM. Tool-calling template fixes have gone through several rounds on the Unsloth GGUF repo.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct)
- **Family** (as declared on Hugging Face): others here built on it: [Qwen3-Coder-30B-A3B-Instruct (Q4_K_M)](../agents-safety/tool-function-calling-small-llms.md#qwen3-coder-30b-a3b-instruct-q4_k_m)
- **Discussion:** [1](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF/discussions/19) · [2](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF/discussions/18) · [3](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF/discussions/10)
- **Popularity:** 1,353 Hugging Face likes · 1,914,214 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50181243) · [2](https://news.ycombinator.com/item?id=49918498) · [3](https://news.ycombinator.com/item?id=50178271)

### Seed-Coder-8B-Base

**neural-model** · by ByteDance Seed · 8.2B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-05 · maintained

- **What it does:** 8B code base model with native fill-in-the-middle tokens (<\[fim-prefix\]>, <\[fim-suffix\]>, <\[fim-middle\]>). Also the starting point Zed used for Zeta 2 and 2.1.
- **Good at:** Clean MIT licence and strong general code ability for its size; handy as a base for your own completion fine-tune.
- **Weak at:** Little community tooling for it as a plain FIM server compared with Qwen2.5-Coder; most people meet it through Zeta.
- **What people say:** Forum chatter is thin: HF threads mostly ask for training data and intermediate checkpoints. Its main real-world footprint is as the base model under Zed's Zeta 2/2.1.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/Seed-Coder-8B-Base) · [Paper](https://arxiv.org/abs/2506.03524)
- **Family** (as declared on Hugging Face): others here built on it: [Seed-Coder-8B-Reasoning](../mid-size-single-job-llms/competitive-programming-reasoners-14b-and-under-rl-trained.md#seed-coder-8b-reasoning), [Zeta 2](../mid-size-single-job-llms/next-edit-prediction.md#zeta-2), [Zeta 2.1](../mid-size-single-job-llms/next-edit-prediction.md#zeta-21)
- **Discussion:** [1](https://huggingface.co/ByteDance-Seed/Seed-Coder-8B-Base/discussions/3) · [2](https://huggingface.co/ByteDance-Seed/Seed-Coder-8B-Base/discussions/4)
- **Popularity:** 74 Hugging Face likes · 1,649 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Seed-Coder-8B-Base natively supports Fill-in-the-Middle (FIM) tasks, where the model is given a prefix and a suffix and asked to predict the missing middle content.” [source](https://huggingface.co/ByteDance-Seed/Seed-Coder-8B-Base)

### Tabby

**tool-app** · by TabbyML · memory need unknown · runs on cpu, nvidia, amd, apple · licence: mixed open-source terms (see repo LICENSE; GitHub shows no single SPDX id) · released 2023-03 · maintained

- **What it does:** Self-hosted AI coding assistant server with completion, chat and repository indexing; can run on a laptop GPU with small FIM models.
- **Good at:** A complete self-hosted server rather than just a plugin.
- **Weak at:** Heavier to operate than a plain llama-server; licence has parts outside Apache.
- **Research note (no link, unverified):** Widely starred (about 34k) but the last repo push seen was mid-2026.
- **Links:** [Repo](https://github.com/TabbyML/tabby)
- **Popularity:** 33,942 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Tabby is a self-hosted AI coding assistant, offering an open-source and on-premises alternative to GitHub Copilot.” [source](https://github.com/TabbyML/tabby)
- **Discussions that name it:** [1](https://github.com/TabbyML/tabby/pull/902)

### Tree-sitter plus language servers

**classical-method** · by community · memory need unknown · runs on cpu, mcu · licence: MIT (tree-sitter) · released 2013 · active

- **What it does:** The non-neural baseline: incremental parsing and language-server completion that propose names and signatures deterministically.
- **Good at:** Always correct syntax and symbol names, zero GPU cost; also provides cheap context (scope, imports) to feed a small FIM model.
- **Weak at:** Cannot write logic or multi-line bodies.
- **Research note (no link, unverified):** Included as the standard comparison point for what a model must beat.
- **Links:** [Repo](https://github.com/tree-sitter/tree-sitter)
- **Popularity:** 27,687 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Tree-sitter is a parser generator tool and an incremental parsing library.” [source](https://github.com/tree-sitter/tree-sitter)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47716583) · [2](https://news.ycombinator.com/item?id=47196352) · [3](https://github.com/tree-sitter/tree-sitter/pull/2438) · [4](https://github.com/tree-sitter/tree-sitter/issues/3296)

### CodeGemma 2B

**neural-model** · by Google · 2.5B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Gemma terms of use · released 2024-04 · stale

- **What it does:** A 2B code-completion model from Google trained specifically for fill-in-the-middle, meant to be fast enough for IDE use.
- **Good at:** Small and fast with a purpose-built FIM format.
- **Weak at:** Gated behind the Gemma licence click-through on HF; older than Qwen2.5-Coder and generally behind it for quality.
- **Research note (no link, unverified):** HF threads are mostly access requests for the gated repo.
- **Links:** [Hugging Face](https://huggingface.co/google/codegemma-2b)
- **Popularity:** 102 Hugging Face likes · 2,190 recent downloads · licence on record: gemma

### Codestral 22B v0.1

**neural-model** · by Mistral AI · 22.2B params · needs about 13.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Mistral Non-Production Licence (non-commercial; research and testing only) · released 2024-05 · stale

- **What it does:** 22B code model trained on 80+ languages with native fill-in-the-middle; fits 16 GB only at roughly 4-bit.
- **Good at:** Broad language coverage and FIM that editors support out of the box.
- **Weak at:** Licence forbids commercial use; the newer Codestral 25.01 was not released as open weights; heavy for as-you-type completion on 16 GB.
- **What people say:** The HF card has a thread asking why Codestral 25.01 is local only for enterprise customers, and a user report that it did not work; people mostly treat it as legacy next to Qwen2.5-Coder.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Codestral-22B-v0.1)
- **Discussion:** [1](https://huggingface.co/mistralai/Codestral-22B-v0.1/discussions/54) · [2](https://huggingface.co/mistralai/Codestral-22B-v0.1/discussions/55)
- **Popularity:** 1,352 Hugging Face likes · 3,699 recent downloads · licence on record: other

### DeepSeek-Coder 1.3B base

**neural-model** · by DeepSeek · 1.3B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: DeepSeek model licence (custom) · released 2023-10 · superseded

- **What it does:** An early small open code model with FIM support that many first-generation local completion setups used.
- **Good at:** Very small and runs anywhere.
- **Weak at:** Superseded by Qwen2.5-Coder 1.5B for quality; custom licence terms.
- **Research note (no link, unverified):** Mostly mentioned historically; HF discussions are export bots and tiny fixes.
- **Links:** [Hugging Face](https://huggingface.co/deepseek-ai/deepseek-coder-1.3b-base)
- **Popularity:** 116 Hugging Face likes · 16,223 recent downloads · licence on record: other

### DeepSeek-Coder-V2-Lite (Base and Instruct)

**neural-model** · by DeepSeek · 15.7B total (2.4B active) params · needs about 10 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: DeepSeek Model Licence (commercial use allowed, with use restrictions) · released 2024-06 · superseded

- **What it does:** 16B mixture-of-experts coder with fill-in-the-middle on the base model; only 2.4B parameters are active, so it is fast on CPU or modest GPUs.
- **Good at:** Fast for its quality because of the small active set; 300+ languages; usable with llama.cpp.
- **Weak at:** Older than Qwen2.5-Coder and Qwen3-Coder; custom licence; HF thread notes the tokenizer config claims 16k context against a 163k config span.
- **What people say:** Still seen in older Continue and Ollama setups; most recent threads have moved to Qwen coders.
- **Links:** [Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct)
- **Discussion:** [1](https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct/discussions/26)
- **Popularity:** 688 Hugging Face likes · 78,460 recent downloads · licence on record: other

### StarCoder2 3B / 7B

**neural-model** · by BigCode (ServiceNow, Hugging Face, NVIDIA) · 3.0B / 7.2B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: bigcode-openrail-m · released 2024-02 · stale

- **What it does:** Open code base models with FIM trained on permissively licensed data, available at 3B, 7B and 15B.
- **Good at:** Clear data provenance and a long-standing licence that many enterprises accept.
- **Weak at:** A 2024 design; newer Qwen and Seed code models are generally preferred for completion quality. The OpenRAIL-M licence carries use restrictions.
- **Research note (no link, unverified):** HF discussions are mostly card corrections.
- **Links:** [Hugging Face](https://huggingface.co/bigcode/starcoder2-3b) · [Repo](https://github.com/bigcode-project/starcoder2)
- **Popularity:** 2,098 GitHub stars · 229 Hugging Face likes · 36,208 recent downloads · licence on record: bigcode-openrail-m
- **How it works, from the project's page** (picked by a model, not rewritten): “The model uses Grouped Query Attention, a context window of 16,384 tokens with a sliding window attention of 4,096 tokens, and was trained using the Fill-in-the-Middle objective on 3+ trillion tokens.” [source](https://huggingface.co/bigcode/starcoder2-3b)

## Where to watch

- ggml-org on GitHub (llama.vim, llama.vscode, llama.cpp FIM presets)
- JetBrains and Qwen and ByteDance-Seed orgs on Hugging Face
- r/LocalLLaMA
- Hacker News Show HN posts for editor plugins
