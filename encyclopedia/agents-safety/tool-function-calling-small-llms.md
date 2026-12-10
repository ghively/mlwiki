# Tool / function calling small LLMs

*Family: [Agents & safety](README.md) · 33 entries · maturity: moving-fast · researched 2026-12-02*

Small language models (and a few tiny non-LLM parsers) that read a user request plus tool definitions and output the right function call with correct arguments.

**Uses:** Local agents and MCP clients on a laptop; Smart-home and voice assistants; On-device phone and wearable actions; Router or executor stage in front of a larger planner; Structured extraction with schemas

## State of play

There are now three tiers. Tiny specialists under 300M (Google FunctionGemma 270M, Cactus Needle 2 and 3 at 14 to 29 MB, TII Falcon-H1-Tiny-Tool-Calling 90M, Multiverse LittleLamb 0.3B) are fast and fit on phones and even microcontrollers, but practitioners agree they need fine-tuning on your own tools and stumble on vague or out-of-scope requests. Mid-size general models from 1B to 9B (Qwen3.5 0.8B to 9B, Gemma 4 E2B/E4B/12B, Granite 4.2 3B/8B, LFM2 and LFM2.5, SmolLM3, Nemotron-3 Nano 4B) now ship native tool-calling templates and are what most people actually run in llama.cpp, Ollama and vLLM. Older dedicated function-calling fine-tunes (xLAM-2, Hammer, Arch-Function, ToolACE, Functionary, Hermes) are still referenced but several are non-commercial or stale. The common local failures are bad chat templates and tool-call parsers, keyword traps on look-alike tools, calling a tool when none fits, and long multi-turn chains. Reliability layers such as Forge (retry, rescue parsing, validation) and constrained decoding often matter more than which 4B model you pick. Reviews in mid-2026 put the practical reliability floor near 4B for general models, with specialist sub-1B callers (Needle, FunctionGemma) working best on single-shot calls; everyone recommends grammar-constrained decoding.

## What's still missing

There is no sub-1B open model that reliably refuses out-of-scope requests and handles multi-turn tool chains without fine-tuning on your tools; chat-template and parser bugs across llama.cpp, Ollama and vLLM remain the main source of local failures. Licence traps for commercial use: xLAM-2 and Hammer 2.1 are CC-BY-NC-4.0 (non-commercial), Arch-Function carries a custom Katanemo licence, and FunctionGemma is under Gemma terms (gated); the plainly permissive choices are the Apache-2.0 and MIT general instruct models such as Phi-4-mini-instruct.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AgentCPM-Explore](#agentcpm-explore) | neural-model | 9.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Agents-A1-4B](#agents-a1-4b) | neural-model | 10.9 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Arch-Function and Arch-Function-Chat (1.5B, 3B, 7B)](#arch-function-and-arch-function-chat-15b-3b-7b) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | Katanemo licence (listed as 'other'; check card) | maintained |
| [Community tool-calling fine-tunes (distil-labs, Home-FunctionGemma, Qwen3 tool-calling)](#community-tool-calling-fine-tunes-distil-labs-home-functiongemma-qwen3-tool-calling) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, phone | mostly Apache-2.0 or Gemma terms | active |
| [Falcon-H1-Tiny-Tool-Calling 90M](#falcon-h1-tiny-tool-calling-90m) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple, phone | Falcon LLM License | active |
| [Forge (tool-call reliability layer)](#forge-tool-call-reliability-layer) | library | 0.1 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT | active |
| [FunctionGemma 270M](#functiongemma-270m) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, phone, browser, npu | Gemma Terms of Use (gated) | active |
| [Gemma 4 (E2B, E4B, 12B, 26B-A4B)](#gemma-4-e2b-e4b-12b-26b-a4b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | active |
| [Gemma 4 26B-A4B-it (UD-Q4_K_M)](#gemma-4-26b-a4b-it-ud-q4_k_m) | neural-model | 18.5 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | active |
| [Gemma 4 31B-it (Q4_K_M)](#gemma-4-31b-it-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | active |
| [GLM-4.7-Flash (Q4_K_M)](#glm-47-flash-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | MIT | active |
| [Granite 4.x (3B and 8B)](#granite-4x-3b-and-8b) | neural-model | 2.2 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [Hammer 2.1 (0.5B to 7B)](#hammer-21-05b-to-7b) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | CC-BY-NC-4.0 (non-commercial; 3B listed as 'other') | maintained |
| [Hermes 3 and Hermes 4 (NousResearch)](#hermes-3-and-hermes-4-nousresearch) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple | Llama 3 licence (Hermes 3 3B); Hermes 4 14B follows its Qwen base | maintained |
| [Home Assistant intents (rule-based sentence templates)](#home-assistant-intents-rule-based-sentence-templates) | classical-method | 50 MB | ≤16 GB | cpu, mcu, phone | CC-BY-4.0 | active |
| [LFM2-1.2B-Tool and LFM2.5 (350M, 1.2B)](#lfm2-12b-tool-and-lfm25-350m-12b) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, npu | LFM Open License (listed as 'other'; check card) | active |
| [LFM2.5-24B-A2B (mixture of experts)](#lfm25-24b-a2b-mixture-of-experts) | neural-model | 14 GB | ≤16 GB | nvidia, apple, amd, cpu | LFM Open License (listed as 'other'; check card) | active |
| [LittleLamb 0.3B Tool-Calling](#littlelamb-03b-tool-calling) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [Ministral 3 3B](#ministral-3-3b) | neural-model | 4 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [Needle 3](#needle-3) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser, mcu, apple, nvidia | Apache-2.0 | active |
| [NVIDIA Nemotron-3 Nano 4B](#nvidia-nemotron-3-nano-4b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | NVIDIA open model licence ('other') | active |
| [Phi-4-mini-instruct](#phi-4-mini-instruct) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT | maintained |
| [Qwen3-Coder-30B-A3B-Instruct (Q4_K_M)](#qwen3-coder-30b-a3b-instruct-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [Qwen3.6-27B (Q4_K_M)](#qwen36-27b-q4_k_m) | neural-model | 18.5 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | active |
| [Qwen3.6-35B-A3B (UD-Q4_K_M)](#qwen36-35b-a3b-ud-q4_k_m) | neural-model | 23.5 GB | 32 GB class | nvidia, apple, amd, cpu | see model card | active |
| [SmolLM3-3B](#smollm3-3b) | neural-model | 2.2 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [ToolACE-2 and ToolACE-2.5 (8B)](#toolace-2-and-toolace-25-8b) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [xLAM-2 (1B, 3B, 8B function-calling)](#xlam-2-1b-3b-8b-function-calling) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 (non-commercial, research) | maintained |
| [Functionary small v3.2](#functionary-small-v32) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple, cpu | MIT | stale |
| [Jan-nano and Osmosis-MCP-4B](#jan-nano-and-osmosis-mcp-4b) | neural-model | 2.8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [Llama-3-Groq-8B-Tool-Use, Gorilla OpenFunctions v2 and NexusRaven V2 (legacy)](#llama-3-groq-8b-tool-use-gorilla-openfunctions-v2-and-nexusraven-v2-legacy) | neural-model | 4.5 GB | ≤16 GB | nvidia, apple, cpu | Llama 3 licence / Apache-2.0 / Nexusflow licence | superseded |
| [Needle 2 and original Needle (26M to 45M)](#needle-2-and-original-needle-26m-to-45m) | neural-model | 30 MB | ≤16 GB | cpu, phone, mcu, browser, apple, nvidia | Apache-2.0 | superseded |

## Entries

### AgentCPM-Explore

**neural-model** · by OpenBMB · 4B params · needs about 9.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** A 4B agent model, fine-tuned from Qwen3-4B-Thinking-2507, for long chains of tool and search calls over many rounds of environment interaction. The maker also published its training and sandbox tooling.
- **Good at:** Deep research style tasks that need dozens of sequential tool calls, sized for on-device use.
- **Weak at:** Built for search and browsing workflows; it is a reasoning model, so responses are long and slow on modest hardware.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/AgentCPM-Explore)

### Agents-A1-4B

**neural-model** · by InternScience (Shanghai AI Lab) · 4B params · needs about 10.9 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** A 4B-parameter agent model from the Agents-A1 family, released after the 35B-A3B version, for multi-step agentic tasks run on a local machine. Its maker also publishes quantized variants of the family.
- **Good at:** Long multi-step agent workflows at a size that fits a single consumer GPU or a Mac with unified memory.
- **Weak at:** Smaller than the 35B-A3B sibling, so it is expected to be less capable on long or complex tasks; the model card gives no independent evaluation here.
- **What people say:** One thread asks whether the reported retry@5 metric is the same as pass@5, arguing that it may not measure context management. The authors reply that the figure is a pass@5 sampling metric.
- **Links:** [Hugging Face](https://huggingface.co/InternScience/Agents-A1-4B) · [Paper](https://arxiv.org/abs/2606.30616)
- **Discussion:** [1](https://huggingface.co/InternScience/Agents-A1-4B/discussions/3)

### Arch-Function and Arch-Function-Chat (1.5B, 3B, 7B)

**neural-model** · by Katanemo · 1.5B / 3B / 7B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Katanemo licence (listed as 'other'; check card) · released 2024-09 · maintained

- **What it does:** Function-calling models used inside Katanemo's agent proxy, with a Chat variant that also asks clarifying questions for missing parameters.
- **Good at:** Parameter gathering and clarification; GGUF builds.
- **Weak at:** Custom licence; overshadowed by newer general models.
- **Research note (no link, unverified):** Mostly reached through quantised third-party GGUF uploads.
- **Links:** [Hugging Face](https://huggingface.co/katanemo/Arch-Function-1.5B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Coder-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct)
- **Popularity:** 18 Hugging Face likes · 538 recent downloads · licence on record: other

### Community tool-calling fine-tunes (distil-labs, Home-FunctionGemma, Qwen3 tool-calling)

**neural-model** · by community · 0.27B to 4B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: mostly Apache-2.0 or Gemma terms · released 2025-09 · active

- **What it does:** Task-specific fine-tunes such as Distil Labs' smart-home FunctionGemma (distilled from a 120B teacher), the acon96 Home-FunctionGemma for Home Assistant, and Qwen3-4B tool-calling GGUFs.
- **Good at:** Narrow domain accuracy far above the base models; tiny.
- **Weak at:** Only good for the trained tool set; vary in quality and licence.
- **What people say:** Distil Labs says its tuned 270M beat its own 120B teacher on multi-turn smart-home tool calls, a claim worth reproducing before trusting.
- **Links:** [Hugging Face](https://huggingface.co/distil-labs/distil-home-assistant-functiongemma)
- **Family** (as declared on Hugging Face): quantized from [FunctionGemma 270M](../agents-safety/tool-function-calling-small-llms.md#functiongemma-270m)
- **Discussion:** [1](https://www.distillabs.ai/blog/making-functiongemma-work-multi-turn-tool-calling-at-270m-parameters/)
- **Popularity:** 25 Hugging Face likes · 1,003 recent downloads · licence on record: apache-2.0

### Falcon-H1-Tiny-Tool-Calling 90M

**neural-model** · by TII · 90M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Falcon LLM License · released 2026-01 · active

- **What it does:** A 90M hybrid Transformer-Mamba model fine-tuned for tool calling, part of the Falcon-H1-Tiny series; GGUF is available.
- **Good at:** Tiny and fast; runs on transformers, vLLM, llama.cpp, Ollama and MLX.
- **Weak at:** Falcon licence rather than Apache; English only; small model brittleness.
- **What people say:** The Falcon-H1-Tiny blog post was on HN; Hub downloads are in the low thousands.
- **Links:** [Hugging Face](https://huggingface.co/tiiuae/Falcon-H1-Tiny-Tool-Calling-90M)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46638176)
- **Popularity:** 17 Hugging Face likes · 2,213 recent downloads · licence on record: other

### Forge (tool-call reliability layer)

**library** · by community (antoinezambelli) · n/a (wraps any local model) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT · released 2026-02 · active

- **What it does:** A Python reliability layer for self-hosted tool calling that adds rescue parsing of malformed calls, retry nudges, response validation and optional required-step workflows around a local model.
- **Good at:** Lifts small local models from unreliable to usable without changing the model; MIT.
- **Weak at:** Speed trade-offs are not measured; the author's claims are self-reported.
- **What people say:** The Show HN thread was large; commenters value harnesses around small models, one asked that speed be measured and not only accuracy.
- **Links:** [Repo](https://github.com/antoinezambelli/forge)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48192383)
- **Popularity:** 2,270 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/antoinezambelli/forge/issues/90) · [2](https://github.com/antoinezambelli/forge/pull/89)

### FunctionGemma 270M

**neural-model** · by Google · 270M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser, npu · licence: Gemma Terms of Use (gated) · released 2025-12 · active

- **What it does:** A Gemma 3 270M model trained for function calling that is meant to be fine-tuned on your own tool set, then run on phones, laptops and edge devices.
- **Good at:** Tiny and fast; full precision runs in about half a gigabyte; fine-tunes well (Google's mobile-actions and smart-home examples); Ollama, llama.cpp, LiteRT and ONNX builds.
- **Weak at:** Base model is weak on multi-turn conversation and gets caught by keyword traps; not a chat model; tool format is brittle if you change it.
- **What people say:** Distil Labs reported the base model does poorly on multi-turn tool calling until fine-tuned, and a community benchmark found it the fastest tested but weak on harder prompts. A Hub thread notes the tool-calling behaviour is learned for one exact definition format, so generic JSON schemas push it out of distribution; others ported it to Android with OpenCL on mid-range phones.
- **Links:** [Hugging Face](https://huggingface.co/google/functiongemma-270m-it) · [Home](https://blog.google/innovation-and-ai/technology/developers-tools/functiongemma/)
- **Family** (as declared on Hugging Face): others here built on it: [Home LLM (Home-FunctionGemma-270m, Home-Llama-3.2-3B)](../ecosystems-hubs-catalogs/home-assistant-add-ons-and-hacs.md#home-llm-home-functiongemma-270m-home-llama-32-3b), [Community tool-calling fine-tunes (distil-labs, Home-FunctionGemma, Qwen3 tool-calling)](../agents-safety/tool-function-calling-small-llms.md#community-tool-calling-fine-tunes-distil-labs-home-functiongemma-qwen3-tool-calling)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46316533) · [2](https://huggingface.co/google/functiongemma-270m-it/discussions/20) · [3](https://huggingface.co/google/functiongemma-270m-it/discussions/23) · [4](https://www.distillabs.ai/blog/making-functiongemma-work-multi-turn-tool-calling-at-270m-parameters/)
- **Popularity:** 1,139 Hugging Face likes · 15,913 recent downloads · licence on record: gemma
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49249984) · [2](https://news.ycombinator.com/item?id=46317511)

### Gemma 4 (E2B, E4B, 12B, 26B-A4B)

**neural-model** · by Google · E2B (5.1B with embeddings) / E4B (8B with embeddings) / 12B / 26B MoE (4B active) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Google's open multimodal family with native function-calling support, thinking mode and agentic positioning; E2B and E4B target phones, the 12B fits laptops and the 26B MoE fits a 16 GB card only at tight 4-bit.
- **Good at:** Apache-2.0 licence, native tool template, multimodal, wide runtime support from llama.cpp to LiteRT.
- **Weak at:** Thinking content must be handled carefully between tool-call turns; bigger variants (31B) do not fit the budget.
- **What people say:** Blog roundups call Gemma 4 the main alternative to Qwen3.5 for agents, one MCP test reporting high well-formed-call rates around 16 GB; the Hub card has millions of downloads.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E4B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-E4B](https://huggingface.co/google/gemma-4-E4B); others here built on it: [OpenVINO model hub on Hugging Face (LLMs, Whisper, Kokoro, rerankers as -ov repos)](../ecosystems-hubs-catalogs/intel-geti-and-openvino-open-model-zoo.md#openvino-model-hub-on-hugging-face-llms-whisper-kokoro-rerankers-as--ov-repos), [Gemma-4-E4B Godot (bekoozkan)](../mid-size-single-job-llms/engine-verified-language-coders.md#gemma-4-e4b-godot-bekoozkan), [HeliosLM HDL E4B](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#helioslm-hdl-e4b)
- **Discussion:** [1](https://www.promptquorum.com/power-local-llm/best-local-models-tool-calling-2026)
- **Popularity:** 1,984 Hugging Face likes · 3,782,915 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Featuring both Dense and Mixture-of-Experts (MoE) architectures, Gemma 4 is well-suited for tasks like text generation, coding, and reasoning.” “They are well-suited for reasoning, agentic workflows, coding, and multimodal understanding.” [source](https://huggingface.co/google/gemma-4-E4B-it)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50690695) · [2](https://news.ycombinator.com/item?id=50718075) · [3](https://news.ycombinator.com/item?id=50699746)

### Gemma 4 26B-A4B-it (UD-Q4_K_M)

**neural-model** · by Google · 26B MoE (4B active) params · needs about 18.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2026-03 · active

- **What it does:** MoE Gemma 4 with tool calling and vision; 16.9 GB at Q4.
- **Good at:** Fast decoding; Q6_K 23 GB fits.
- **Weak at:** MoE routing is sensitive to an 8-bit KV cache.
- **What people say:** Commenters use Gemma 4 26B-A4B as a daily driver on a 16 GB RTX 4080, where its mixture-of-experts speed and a quantized KV cache keep a 32k context usable. On a small RISC-V board, one reports only a few tokens per second, though faster than dense models of the same family, at low power.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Gemma 4 26B-A4B-it (UD-Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#gemma-4-26b-a4b-it-ud-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50337615) · [2](https://news.ycombinator.com/item?id=49151178)
- **Popularity:** 1,344 Hugging Face likes · 5,271,584 recent downloads · licence on record: apache-2.0

### Gemma 4 31B-it (Q4_K_M)

**neural-model** · by Google · 31B params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2026-03 · active

- **What it does:** Dense Gemma 4 with function calling and vision; Q4_K_M 18.3 GB.
- **Good at:** Strong all-rounder; Q5_K_M 21.7 GB also fits.
- **Weak at:** Dense; long context KV adds up.
- **What people say:** Commenters use Gemma 4 31B for chat and coding. One uses the QAT variant daily with opencode and reports much better speed after llama.cpp added MTP support. Other reports are less positive: one finds it slow on an M1 Max laptop, one suspects a chat-template problem, and one says it missed distant objects at lower image resolution, which raised the cost of a camera task.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/gemma-4-31B-it-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Gemma 4 31B-it (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#gemma-4-31b-it-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48560960) · [2](https://news.ycombinator.com/item?id=49100850) · [3](https://news.ycombinator.com/item?id=48727874) · [4](https://news.ycombinator.com/item?id=49527182)
- **Popularity:** 694 Hugging Face likes · 561,565 recent downloads · licence on record: apache-2.0

### GLM-4.7-Flash (Q4_K_M)

**neural-model** · by Z.ai · 30B MoE params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: MIT · released 2026-01 · active

- **What it does:** Agentic MoE model with tool calling; MXFP4 17.0 GB, Q4_K_M 18.3 GB.
- **Good at:** MIT, popular quant base.
- **Weak at:** Large community fine-tune spread, quality varies.
- **What people say:** One commenter ran their own laptop action tests and found GLM-4.7-Flash scored lowest of three small local models, behind Gemma 4 26B and a 9B Qwen model. Another says it works on their hardware.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/GLM-4.7-Flash-GGUF)
- **Family** (as declared on Hugging Face): quantized from [GLM-4.7-Flash (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#glm-47-flash-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50088324) · [2](https://news.ycombinator.com/item?id=50220064)
- **Popularity:** 750 Hugging Face likes · 277,139 recent downloads · licence on record: mit

### Granite 4.x (3B and 8B)

**neural-model** · by IBM · 3B / 8B params · needs about 2.2 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** IBM's enterprise-oriented small models, positioned for tool use and RAG, with the 4.2 refresh in August 2026 and official GGUF builds.
- **Good at:** Clear Apache-2.0 provenance, official GGUF, hybrid architectures that are light on memory.
- **Weak at:** Best at temperature zero; behind Qwen on reported tool scores in roundups.
- **What people say:** Roundups call Granite 4.2 8B the license-clean alternative for tool calling and note IBM advises running at temperature 0.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF)
- **Family** (as declared on Hugging Face): quantized from [ibm-granite/granite-4.2-8b](https://huggingface.co/ibm-granite/granite-4.2-8b)
- **Discussion:** [1](https://vdf.ai/blog/best-small-language-models/)
- **Popularity:** 52 Hugging Face likes · 303,177 recent downloads · licence on record: apache-2.0

### Hammer 2.1 (0.5B to 7B)

**neural-model** · by MadeAgents · 0.5B / 1.5B / 3B / 7B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: CC-BY-NC-4.0 (non-commercial; 3B listed as 'other') · released 2024-12 · maintained

- **What it does:** Qwen2.5-Coder based lightweight function-calling models that use function masking to cut over-reliance on function names; integrated into Google AI Edge for on-device use.
- **Good at:** Sub-1B tool caller with a mobile path (Google AI Edge, ExecuTorch).
- **Weak at:** Non-commercial; not updated since 2025.
- **What people say:** The only relevant comment points to the Berkeley Function Calling Leaderboard, noting that Hammer2.1-3b looked like the strongest model under 7B parameters there, with the 1.5B variant also ranking well relative to GPT-4o.
- **Links:** [Hugging Face](https://huggingface.co/MadeAgents/Hammer2.1-0.5b) · [Paper](https://arxiv.org/abs/2410.04587)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Coder-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43465596)
- **Popularity:** 6 Hugging Face likes · 576 recent downloads · licence on record: cc-by-nc-4.0

### Hermes 3 and Hermes 4 (NousResearch)

**neural-model** · by Nous Research · 3B / 14B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Llama 3 licence (Hermes 3 3B); Hermes 4 14B follows its Qwen base · released 2024-12 · maintained

- **What it does:** Instruction models trained to emit tool calls in the Hermes XML format, which vLLM, SmolLM3 and Jan-nano parsers copy.
- **Good at:** The Hermes tool format is a de facto standard; strong agent personality tuning.
- **Weak at:** Licence differs by size; the bigger Hermes 4.3 36B does not fit.
- **Research note (no link, unverified):** The format outlived the models: several newer small models document 'hermes' as their tool-call parser.
- **Links:** [Hugging Face](https://huggingface.co/NousResearch/Hermes-3-Llama-3.2-3B)
- **Popularity:** 186 Hugging Face likes · 4,020 recent downloads · licence on record: llama3

### Home Assistant intents (rule-based sentence templates)

**classical-method** · by Open Home Foundation / Home Assistant · needs about 50 MB of memory (estimate) · runs on cpu, mcu, phone · licence: CC-BY-4.0 · released 2022-12 · active

- **What it does:** Hand-written sentence templates that match spoken commands to device actions locally, with no model at all; the non-neural baseline small tool-calling models are compared with.
- **Good at:** Deterministic, instant, works offline on a Raspberry Pi in many languages.
- **Weak at:** Cannot understand phrasings you did not template; no argument inference.
- **What people say:** Smart-home users on the Needle threads said they want models that handle messy phrasing the templates miss, but also said a failure to refuse unknown requests would be worse.
- **Links:** [Repo](https://github.com/home-assistant/intents)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48111896)
- **Popularity:** 638 GitHub stars · licence on record: CC-BY-4.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35952075) · [2](https://news.ycombinator.com/item?id=35951928)

### LFM2-1.2B-Tool and LFM2.5 (350M, 1.2B)

**neural-model** · by Liquid AI · 350M / 1.2B params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, npu · licence: LFM Open License (listed as 'other'; check card) · released 2025-09 · active

- **What it does:** Non-thinking models built for concise, precise tool calling on edge devices; LFM2-1.2B-Tool is the dedicated tool fine-tune and LFM2.5 Instruct models recommend JSON tool lists in the system prompt.
- **Good at:** Low latency on phones and CPUs; ONNX and GGUF builds; part of a family that also covers vision and audio.
- **Weak at:** Non-Apache licence; best for short tool chains.
- **What people say:** The tool model has well over a hundred likes on the Hub and LFM2.5-350M has a quarter of a million downloads, showing steady edge adoption.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2-1.2B-Tool)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2-1.2B](https://huggingface.co/LiquidAI/LFM2-1.2B)
- **Discussion:** [1](https://huggingface.co/LiquidAI/LFM2-1.2B-Tool/discussions/1)
- **Popularity:** 123 Hugging Face likes · 678 recent downloads · licence on record: other

### LFM2.5-24B-A2B (mixture of experts)

**neural-model** · by Liquid AI · 24B total, about 2B active params · needs about 14 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: LFM Open License (listed as 'other'; check card) · released 2026-02 · active

- **What it does:** A sparse MoE that Liquid positions for tool-calling agents on consumer hardware because only about 2B parameters are active per token.
- **Good at:** Fast tokens per second for its quality because of the small active set.
- **Weak at:** Quantized it nearly fills a 16 GB card, leaving little room for context.
- **What people say:** Very widely downloaded (the GGUF re-uploads exceed a million each); Liquid's blog describes tool-calling agents on consumer hardware.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF) · [Home](https://www.liquid.ai/blog/no-cloud-tool-calling-agents-consumer-hardware-lfm2-24b-a2b)
- **Family** (as declared on Hugging Face): quantized from [LiquidAI/LFM2.5-24B-A2B](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47264535)
- **Popularity:** 277 Hugging Face likes · 134,934 recent downloads · licence on record: other

### LittleLamb 0.3B Tool-Calling

**neural-model** · by Multiverse Computing · 293M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** A compressed (about half the original size) 0.3B model with native tool calling and a thinking or non-thinking mode.
- **Good at:** Apache-2.0 sub-half-gigabyte tool caller with a reasoning switch.
- **Weak at:** Little independent testing; small community.
- **Research note (no link, unverified):** Downloads are in the hundreds.
- **Links:** [Hugging Face](https://huggingface.co/MultiverseComputingCAI/LittleLamb-ToolCalling)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Popularity:** 4 Hugging Face likes · 843 recent downloads · licence on record: apache-2.0

### Ministral 3 3B

**neural-model** · by Mistral AI · 3B params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** Smallest Ministral 3 model with native function calling, structured outputs, vision input and 256K context; base, instruct and reasoning variants.
- **Good at:** Apache licence; function calling plus image input at 3B.
- **Weak at:** Community testing on a Jetson Orin Nano reported many hallucinations despite good tool-call behaviour.
- **What people say:** Practitioners mostly use Ministral 3 3B for narrow, well-scoped jobs: one builder reports it works really well for extracting companies, people, events and bills into a local knowledge graph, and another uses it for local financial data extraction from emails. One daily-drives the Reasoning variant for quick coding lookups at fast local speeds and prefers it to similar-size Qwen models, while others call it promising but still needing work. The 3B vision model also runs in the browser via WebGPU after a roughly 3GB download, though the demo results were described as okay rather than earth-shattering.
- **Links:** [Home](https://docs.mistral.ai/models/ministral-3-3b-25-12)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47407600) · [2](https://news.ycombinator.com/item?id=47296018) · [3](https://news.ycombinator.com/item?id=47109794) · [4](https://news.ycombinator.com/item?id=48174686) · [5](https://news.ycombinator.com/item?id=47089079) · [6](https://news.ycombinator.com/item?id=46123976)

### Needle 3

**neural-model** · by Cactus Compute · 29M to 121M (nested subnetworks of 2 to 20 layers) params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser, mcu, apple, nvidia · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** A single 8 to 29 MB binary that does tool calling, grammar-constrained structured extraction and text embeddings, returning a confidence score and an empty list when no tool fits.
- **Good at:** Runs on a Raspberry Pi, phones, watches and in WebAssembly; confidence gating and regex triggers; LoRA fine-tuning and 4-bit export.
- **Weak at:** Not for open-ended chat; each extra tool raises the risk of misrouting; vague requests get guessed; data is proprietary.
- **What people say:** The Show HN thread had many users reporting it failed on casual phrasings ('more light', conditional commands) or mapped odd phrasing to the wrong device, and asked the authors to state the anti-use cases clearly. Some called the 'beats a big model' framing dubious. On the Show HN thread for the 26M original, users liked its speed and browser builds and got correct send_email and weather chains, but others saw wrong tools chosen, garbled emails, failed compound requests and doubts about distilling from Gemini.
- **Links:** [Hugging Face](https://huggingface.co/Cactus-Compute/needle3) · [Repo](https://github.com/cactus-compute/cactus) · [Home](https://cactuscompute.com/needle)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49748553) · [2](https://hn.svelte.dev/item/48111896)
- **Popularity:** 15,050 GitHub stars · 429 Hugging Face likes · 203,445 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49760514) · [2](https://news.ycombinator.com/item?id=49758934) · [3](https://news.ycombinator.com/item?id=49757531)

### NVIDIA Nemotron-3 Nano 4B

**neural-model** · by NVIDIA · 4B (hybrid Mamba) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: NVIDIA open model licence ('other') · released 2026-03 · active

- **What it does:** A 4B hybrid model with a very long context (up to 262k tokens in the serving example) and an official vLLM tool-call parser setting.
- **Good at:** Long context on a small card; FP8 and GGUF builds from NVIDIA itself.
- **Weak at:** Custom NVIDIA licence; needs a specific parser flag for tools.
- **What people say:** One practitioner testing agentic SQL generation called Nemotron-3 Nano 4B the best 4B model they had found, ahead of Qwen 4B, and said it matched Gemma-4-E2B's score and was a great result for a small model.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16)
- **Family** (as declared on Hugging Face): fine-tuned from [NVIDIA Nemotron Nano 9B v2](../mid-size-single-job-llms/small-math-reasoners.md#nvidia-nemotron-nano-9b-v2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47622694)
- **Popularity:** 137 Hugging Face likes · 296,746 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “NVIDIA-Nemotron-3-Nano-4B-BF16 is a small language model (SLM) trained from scratch by NVIDIA, and designed as a unified model for both reasoning and non-reasoning tasks.” [source](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It targets key-uses including AI gaming NPCs (teammates / companions), local voice assistants (for devices, apps, and games), and IoT automation.” [source](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16)

### Phi-4-mini-instruct

**neural-model** · by Microsoft · 3.8B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT · released 2025-02 · maintained

- **What it does:** Small dense instruct model with native function-calling format, widely pitched as a single-pick small agent model.
- **Good at:** Permissive licence; native tool tokens; fits an 8 GB GPU quantized.
- **Weak at:** Weaker multilingual and knowledge; reliability still drops on multi-step plans.
- **What people say:** A July 2026 agent-capability review ranked it the top small pick, paired with grammar-constrained decoding; footprint is an estimate for Q4.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Phi-4-mini-instruct)
- **Discussion:** [1](https://d-central.tech/local-llm-agent-capability/)
- **Popularity:** 889 Hugging Face likes · 300,316 recent downloads · licence on record: mit

### Qwen3-Coder-30B-A3B-Instruct (Q4_K_M)

**neural-model** · by Qwen · 30B MoE (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Coding model with function-calling support for agent harnesses.
- **Good at:** Popular local coding-agent backbone; fast MoE.
- **Weak at:** Older than Qwen3.6 line.
- **What people say:** One commenter calls Qwen3-Coder-30B-A3B an outdated non-reasoning model that newer models from the same family beat at a smaller size. Others use it as a coding agent: one plans to keep running it under llama-server, and another pairs it with a planner model under vLLM and OpenCode.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-Coder-30B-A3B-Instruct](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#qwen3-coder-30b-a3b-instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50181243) · [2](https://news.ycombinator.com/item?id=50178271) · [3](https://news.ycombinator.com/item?id=48522459)
- **Popularity:** 1,214 Hugging Face likes · 1,225,804 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49918498)

### Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507

**neural-model** · by Alibaba Qwen · 0.8B / 2B / 4B / 9B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** General multimodal models with native tool-calling templates; the 9B is widely named the best small agent model, and the older Qwen3-4B-Instruct-2507 remains the most downloaded 4B tool-capable model.
- **Good at:** Reliable parsers in vLLM, llama.cpp and Ollama; huge ecosystem of fine-tunes; Apache-2.0; 0.8B and 2B reach phones.
- **Weak at:** General-purpose rather than tool-specialised; thinking mode and templates can confuse tool parsers; multi-step chains degrade on the smallest sizes.
- **What people say:** Blog roundups of local tool-calling models name Qwen3.5-9B as the leading small pick, with Granite 4.2 as the licence-clean alternative and Gemma 4 as the main rival; these roundups lean on vendor-reported scores, so treat them with caution.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-9B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-9B-Base](https://huggingface.co/Qwen/Qwen3.5-9B-Base); others here built on it: [scadcoder-qwen3.5-9b](../long-tail-domains/text-to-cad.md#scadcoder-qwen35-9b), [Estragon-9B](../mid-size-single-job-llms/engine-verified-language-coders.md#estragon-9b), [CaptchaKraken v1.2](../security-ops/captcha-and-visual-challenge-solving-threat-model-beside-bot-defence.md#captchakraken-v12), [Clairic-flash](../documents-text/receipt-and-invoice-extraction-to-json.md#clairic-flash), [Cloudflare Clef Flash (9B)](../agents-safety/decision-pick-one-of-n-encoders.md#cloudflare-clef-flash-9b), [Lumine 2](../robotics-games-simulation/game-playing-and-npc-agents.md#lumine-2) and 10 more
- **Discussion:** [1](https://www.promptquorum.com/power-local-llm/best-local-models-tool-calling-2026) · [2](https://vdf.ai/blog/best-local-llm-for-agents-tool-calling/)
- **Popularity:** 2,390 Hugging Face likes · 5,354,462 recent downloads · licence on record: apache-2.0

### Qwen3.6-27B (Q4_K_M)

**neural-model** · by Qwen · 27B params · needs about 18.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2026-04 · active

- **What it does:** Dense general model with native tool calling.
- **Good at:** Agentic tool use at 27B; Q5_K_M 19.5 GB and Q6_K 22.5 GB also fit.
- **Weak at:** Dense, slower on unified memory than MoE.
- **What people say:** Commenters report that Qwen3.6-27B slows on long contexts but speeds up on code when n-gram speculation is enabled. One says the successor Qwen3.8-27B is a large step up and good enough to be a daily driver, while another doubts that 3.6 can replace a hosted model for them.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3.6-27B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.6-27B (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#qwen36-27b-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50134730) · [2](https://news.ycombinator.com/item?id=49902883) · [3](https://news.ycombinator.com/item?id=49898703)
- **Popularity:** 973 Hugging Face likes · 299,980 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50337717) · [2](https://news.ycombinator.com/item?id=50066138)

### Qwen3.6-35B-A3B (UD-Q4_K_M)

**neural-model** · by Qwen · 35B MoE (3B active) params · needs about 23.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: see model card · released 2026-04 · active

- **What it does:** MoE general model with tool calling; 22.1 GB at UD-Q4_K_M.
- **Good at:** Fast decoding for its size; widely downloaded.
- **Weak at:** Tight on 32 GB with long context.
- **What people say:** Commenters report that Qwen3.6-35B-A3B runs at a good speed on modest hardware, including a 48 GB MacBook, a 16 GB laptop GPU and an 8 GB desktop GPU with ample system RAM. One uses it for speaker attribution and grammar in an audiobook narration app, and another says speculative decoding makes it very fast on Apple silicon.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.6 (35B-A3B)](../ecosystems-hubs-catalogs/ollama-library.md#qwen36-35b-a3b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50783297) · [2](https://news.ycombinator.com/item?id=50757521) · [3](https://news.ycombinator.com/item?id=50635894) · [4](https://news.ycombinator.com/item?id=50604786)
- **Popularity:** 1,853 Hugging Face likes · 2,029,988 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50589356)

### SmolLM3-3B

**neural-model** · by Hugging Face · 3.1B params · needs about 2.2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** A fully open 3B model with dual thinking modes and tool calling through either XML JSON tools or Python-style tool calls.
- **Good at:** Fully open recipe and weights; both tool formats; works with vLLM's hermes parser.
- **Weak at:** Older than the 2026 families; behind Qwen3.5 4B on agentic tasks in common opinion.
- **What people say:** Practitioners mention running SmolLM3-3B on-device, such as a demo on an iPhone with speech recognition and text-to-speech, and fine-tuning it with LoRA on new Blackwell hardware. At launch it did not work out of the box in llama.cpp or Ollama, so people used MLX-LM or built llama.cpp from source, and Unsloth shipped chat template fixes and GGUF builds.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolLM3-3B)
- **Family** (as declared on Hugging Face): fine-tuned from [HuggingFaceTB/SmolLM3-3B-Base](https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45201174) · [2](https://news.ycombinator.com/item?id=46351354) · [3](https://news.ycombinator.com/item?id=44507822) · [4](https://news.ycombinator.com/item?id=44504715)
- **Popularity:** 1,086 Hugging Face likes · 142,179 recent downloads · licence on record: apache-2.0

### ToolACE-2 and ToolACE-2.5 (8B)

**neural-model** · by Team-ACE · 8B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** Llama 3.1 8B fine-tunes on the ToolACE synthetic function-calling data pipeline.
- **Good at:** Apache-2.0 licence and open data recipe.
- **Weak at:** Old Llama base; less used than Qwen or Gemma based tools.
- **Research note (no link, unverified):** Over fifty likes on the Hub; the GGUF re-uploads have more downloads than the original.
- **Links:** [Hugging Face](https://huggingface.co/Team-ACE/ToolACE-2-Llama-3.1-8B)
- **Family** (as declared on Hugging Face): fine-tuned from [Llama 3.1 8B Instruct](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#llama-31-8b-instruct)
- **Popularity:** 53 Hugging Face likes · 287 recent downloads · licence on record: apache-2.0

### xLAM-2 (1B, 3B, 8B function-calling)

**neural-model** · by Salesforce AI Research · 1.5B / 3B / 8B (70B also exists) params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial, research) · released 2025-03 · maintained

- **What it does:** Large action models trained with the APIGen-MT multi-turn data pipeline for tool use and multi-turn agent conversations, with GGUF files for the 3B and 8B.
- **Good at:** Strong multi-turn tool use for its size, per its authors; the 8B has a quarter of a million downloads.
- **Weak at:** Non-commercial licence blocks product use; Hub threads about tool-response and streaming handling.
- **What people say:** Hub threads ask how to handle tool responses and tool use with streaming; adoption is high despite the licence.
- **Links:** [Hugging Face](https://huggingface.co/Salesforce/Llama-xLAM-2-8b-fc-r) · [Paper](https://arxiv.org/abs/2504.03601)
- **Discussion:** [1](https://huggingface.co/Salesforce/Llama-xLAM-2-8b-fc-r/discussions/3) · [2](https://huggingface.co/Salesforce/Llama-xLAM-2-8b-fc-r/discussions/4)
- **Popularity:** 66 Hugging Face likes · 218,674 recent downloads · licence on record: cc-by-nc-4.0

### Functionary small v3.2

**neural-model** · by MeetKai · 8B params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: MIT · released 2024-08 · stale

- **What it does:** A Llama 3.1 8B fine-tune that decides when to call functions, supports parallel calls and its own prompt template, with llama-cpp-python integration.
- **Good at:** MIT licence and mature llama.cpp and vLLM support.
- **Weak at:** Not updated since 2024; custom prompt template.
- **Research note (no link, unverified):** Still downloaded but eclipsed by native tool-calling templates in general models.
- **Links:** [Hugging Face](https://huggingface.co/meetkai/functionary-small-v3.2)
- **Popularity:** 39 Hugging Face likes · 6,478 recent downloads · licence on record: mit

### Jan-nano and Osmosis-MCP-4B

**neural-model** · by Menlo Research / Osmosis AI · 4B each params · needs about 2.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-05 · stale

- **What it does:** Qwen3-4B fine-tunes optimised for Model Context Protocol tool use and tool-augmented research, with a 128k context variant.
- **Good at:** Small MCP-oriented agents on a laptop.
- **Weak at:** Surpassed by Qwen3.5 4B and newer; limited upkeep.
- **Research note (no link, unverified):** Jan-nano has hundreds of likes and a lot of third-party GGUF merges, which shows how popular a small MCP researcher was in mid-2025.
- **Links:** [Hugging Face](https://huggingface.co/Menlo/Jan-nano) · [Home](https://huggingface.co/osmosis-ai/osmosis-mcp-4b)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-4B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-4b)
- **Popularity:** 510 Hugging Face likes · 1,057 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Jan-Nano is a compact 4-billion parameter language model specifically designed and trained for deep research tasks.” [source](https://huggingface.co/Menlo/Jan-nano)

### Llama-3-Groq-8B-Tool-Use, Gorilla OpenFunctions v2 and NexusRaven V2 (legacy)

**neural-model** · by Groq / Berkeley / Nexusflow · 7B to 13B params · needs about 4.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Llama 3 licence / Apache-2.0 / Nexusflow licence · released 2023-12 · superseded

- **What it does:** The 2023 and 2024 wave of open function-calling models, now mostly historical references and baselines.
- **Good at:** Historic landmarks; GGUF available.
- **Weak at:** Superseded by native tool use in general models; no maintenance.
- **Research note (no link, unverified):** Still turn up in old tutorials; new projects choose Qwen, Gemma or Granite instead.
- **Links:** [Hugging Face](https://huggingface.co/gorilla-llm/gorilla-openfunctions-v2)
- **Popularity:** 247 Hugging Face likes · 174 recent downloads · licence on record: apache-2.0

### Needle 2 and original Needle (26M to 45M)

**neural-model** · by Cactus Compute · 26M (v1) / 45M (v2) params · needs about 30 MB of memory (estimate) · runs on cpu, phone, mcu, browser, apple, nvidia · licence: Apache-2.0 · released 2026-05 · superseded

- **What it does:** Earlier Needle releases: a 26M distilled tool-calling model and a 45M 'simple attention network' that is a single 14 MB binary needing about 28 MB of RAM, with byte-level grammar constraints and a learned confidence head.
- **Good at:** Extreme size; reported running on ESP32-class chips; hundreds of tokens a second on a Pi 5.
- **Weak at:** Superseded by Needle 3; the web demo gave poor answers on casual phrasing; the original was distilled from a hosted model, which an HN commenter said breaches that provider's terms.
- **What people say:** On the first launch a commenter flagged the terms-of-service issue with distilling Gemini, and on Needle 2 several people showed the demo mis-handling simple smart-home requests, wanting it to ignore queries it did not understand.
- **Links:** [Hugging Face](https://huggingface.co/Cactus-Compute/needle2) · [Repo](https://github.com/cactus-compute/needle)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48111896) · [2](https://news.ycombinator.com/item?id=49246804)
- **Popularity:** 14 GitHub stars · 340 Hugging Face likes · 2,012 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co/google
- huggingface.co/Cactus-Compute
- huggingface.co/LiquidAI
- huggingface.co/Qwen
- huggingface.co/ibm-granite
- Berkeley Function Calling Leaderboard (no scores quoted here)
- r/LocalLLaMA tool-calling and template threads
- llama.cpp issues about tool-call parsers
