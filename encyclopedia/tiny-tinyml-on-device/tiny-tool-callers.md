# Tiny tool callers

*Family: [Tiny, TinyML & on-device](README.md) · 18 entries · maturity: moving-fast · researched 2026-12-02*

Very small models whose only job is to read a request plus a list of tool/function definitions and output the right function call with arguments (usually as JSON), or to refuse when nothing fits.

**Uses:** voice and smart-home command routing (the 'lights on' problem); phone and wearable device actions; front-door router that decides whether to call a bigger model; structured extraction into a schema; offline agents on Raspberry Pi or microcontrollers

## State of play

In 2026 this became a distinct genre. Google's FunctionGemma 270M (Dec 2025) established the pattern: a 270M base that is only reliable after you fine-tune it on your own tools. Cactus Compute then pushed the floor much lower with Needle, a 26-30M model distilled from Gemini (March 2026), Needle 2 (45M, a 14 MB binary that runs in about 28 MB of RAM) and Needle 3 (8-29 MB variants that also do structured extraction and embeddings), all shipped with their own engine, a grammar that forces valid JSON and a confidence score. TII added a 90M tool-calling Falcon-H1-Tiny, Liquid tuned LFM2.5 230M/350M for tool use, and the Salesforce xLAM, Hammer, Arch-Function and Dria Tiny-Agent lines (0.5-1.5B) are the earlier generation, several non-commercial. The honest consensus from HN threads is that these are fast routers for a closed, known set of tools: users report they can handle about ten tools before getting confused, execute unsafe or absurd requests with confident-looking scores, and fail on indirect phrasing ('it's too cold'), so you need confidence thresholds, a no-tool path and a fine-tune on your own data. Dataset quality matters as much as model size.

## What's still missing

No open tiny tool caller is trustworthy beyond about ten tools or on vague phrasing without fine-tuning; nothing small is trained to refuse unsafe or out-of-domain actions reliably, and most sub-1B options are non-commercial or custom-licensed.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Arch-Function (1.5B / 3B)](#arch-function-15b--3b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Katanemo research licence (custom) | maintained |
| [Arch-Router-1.5B](#arch-router-15b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Katanemo licence (Hub tag 'other') | maintained |
| [Cactus engine](#cactus-engine) | library | ? | ? | cpu, phone, browser, mcu, apple, npu | Apache-2.0 | active |
| [Constrained decoding (grammar / JSON-schema)](#constrained-decoding-grammar--json-schema) | classical-method | ? | ? | cpu, nvidia, apple, amd | varies by library (mostly MIT/Apache-2.0) | active |
| [Falcon-H1-Tiny-Tool-Calling-90M](#falcon-h1-tiny-tool-calling-90m) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, phone | Falcon-LLM License (custom) | active |
| [FunctionGemma 270M](#functiongemma-270m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Gemma Terms of Use (gated) | active |
| [Hammer 2.1 (0.5B / 1.5B)](#hammer-21-05b--15b) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, phone | CC-BY-NC-4.0 for 2.1 (Hammer 2.0 0.5B was CC-BY-4.0) | maintained |
| [Home-FunctionGemma-270m and distil-home-assistant-functiongemma](#home-functiongemma-270m-and-distil-home-assistant-functiongemma) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone | Gemma Terms of Use (Home-FunctionGemma); Apache-2.0 declared on the Distil Labs card (derived from a Gemma model, so check the Gemma terms) | active |
| [Jan-v1-edge](#jan-v1-edge) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [LFM2-350M-Extract](#lfm2-350m-extract) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, npu | LFM Open License (custom) | active |
| [LFM2.5 230M / 350M and LFM2-1.2B-Tool](#lfm25-230m--350m-and-lfm2-12b-tool) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone, npu | LFM Open License v1.0 (custom; free below US$10M annual revenue) | active |
| [Needle 3](#needle-3) | neural-model | 30 MB | ≤16 GB | cpu, phone, browser, mcu, apple, nvidia | Apache-2.0 (per the Hugging Face card; the product page does not state one) | active |
| [xLAM-2 1B / 3B function-calling](#xlam-2-1b--3b-function-calling) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 (non-commercial) | maintained |
| [Needle (v1, 26-30M)](#needle-v1-26-30m) | neural-model | 50 MB | ≤16 GB | cpu, apple, nvidia | MIT | superseded |
| [Needle 2](#needle-2) | neural-model | 30 MB | ≤16 GB | cpu, phone, browser, mcu, apple | Apache-2.0 | superseded |
| [Octopus v2](#octopus-v2) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple, phone | CC-BY-NC-4.0 (non-commercial) | superseded |
| [Tiny-Agent-a (0.5B / 1.5B / 3B)](#tiny-agent-a-05b--15b--3b) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (0.5B and 1.5B); 'other' for 3B | stale |
| [TinyAgent 1.1B](#tinyagent-11b) | neural-model | 0.7 GB | ≤16 GB | cpu, apple, nvidia | not stated on the model card | stale |

## Entries

### Arch-Function (1.5B / 3B)

**neural-model** · by Katanemo · 1.5B, 3B, 7B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Katanemo research licence (custom) · released 2024-09 · maintained

- **What it does:** Function-calling models that power the Arch gateway for agentic apps, with Chat variants and GGUF builds.
- **Good at:** Fast routing and function selection for agent gateways.
- **Weak at:** Custom licence; larger than the 270M tier.
- **What people say:** Commenters, including the team behind it, describe Arch-Function as a fast open model that pulls parameter values out of a prompt and picks which functions to call. It can be used directly from Hugging Face or through the Arch gateway for agent workflows.
- **Links:** [Hugging Face](https://huggingface.co/katanemo/Arch-Function-1.5B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Coder-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42188057) · [2](https://news.ycombinator.com/item?id=42187951)
- **Popularity:** 18 Hugging Face likes · 538 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43274719)

### Arch-Router-1.5B

**neural-model** · by Katanemo · 1.5B (Qwen2.5-1.5B base) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Katanemo licence (Hub tag 'other') · released 2025-06 · maintained

- **What it does:** A preference-aligned router that reads a conversation and a list of route descriptions and returns which model or tool route should handle it, instead of calling the tools itself.
- **Good at:** Cheap routing between local and bigger models by domain or action policy.
- **Weak at:** Custom licence; only picks routes, does not call tools.
- **What people say:** Commenters describe Arch-Router as a 1.5B model that routes each request to a model or tool based on user-written route descriptions. The team says its GGUF quantized build performs about the same as the full model.
- **Links:** [Hugging Face](https://huggingface.co/katanemo/Arch-Router-1.5B) · [Paper](https://arxiv.org/abs/2506.16655)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44437364) · [2](https://news.ycombinator.com/item?id=44601319)
- **Popularity:** 287 Hugging Face likes · 183,892 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce a preference-aligned routing framework that guides model selection by matching queries to user-defined domains (e.g., travel) or action types (e.g., image editing) -- offering a practical mechanism to encode preferences in routing decisions.” “Specifically, we introduce Arch-Router, a compact 1.5B model that learns to map queries to domain-action preferences for model routing decisions.” [source](https://huggingface.co/katanemo/Arch-Router-1.5B)

### Cactus engine

**library** · by Cactus Compute · memory need unknown · runs on cpu, phone, browser, mcu, apple, npu · licence: Apache-2.0 · released 2026 · active

- **What it does:** The on-device runtime and Python package (pip install cactus-compute) that runs Needle and other small models with a @cactus.tool decorator, schema grammars and hybrid on-device/cloud routing; also hosts speech (Whistle ASR) and small vision models.
- **Good at:** One engine for phones, wearables and Pi-class boards.
- **Weak at:** Younger ecosystem than llama.cpp; a Hub discussion complains that old runtime wheels were removed for published releases.
- **What people say:** A user asked the vendor to preserve runtime wheels required by published releases, a sign people depend on it but versioning is fragile.
- **Links:** [Hugging Face](https://huggingface.co/Cactus-Compute/cactus)
- **Discussion:** [1](https://huggingface.co/Cactus-Compute/needle3/discussions)
- **Popularity:** 39 Hugging Face likes · 2,134 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “One engine runs text, speech and vision locally.” [source](https://huggingface.co/Cactus-Compute/cactus)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49257569)

### Constrained decoding (grammar / JSON-schema)

**classical-method** · by community (llama.cpp GBNF, Outlines, XGrammar and similar) · memory need unknown · runs on cpu, nvidia, apple, amd · licence: varies by library (mostly MIT/Apache-2.0) · released 2023 · active

- **What it does:** A non-neural trick that masks the model's next-token choices so output must match a grammar or JSON schema; it makes even a base 270M-600M model emit parseable tool calls and stops invented categories.
- **Good at:** Guarantees syntactically valid JSON and valid tool names from any small model.
- **Weak at:** Guarantees syntax, not that the chosen tool or argument is correct.
- **What people say:** An HN commenter asked whether a grammar would fix a fine-tuned Qwen 0.6B inventing categories, and other users' Needle experiments depend on this approach; Needle ships its own byte-level grammar.
- **Discussion:** [1](https://news.ycombinator.com/item?id=48623434)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50246423) · [2](https://news.ycombinator.com/item?id=50246270) · [3](https://news.ycombinator.com/item?id=50246079) · [4](https://news.ycombinator.com/item?id=50245873)

### Falcon-H1-Tiny-Tool-Calling-90M

**neural-model** · by TII · 90M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: Falcon-LLM License (custom) · released 2026-01 · active

- **What it does:** A 90M hybrid transformer/Mamba model fine-tuned for tool calling, part of the Falcon-H1-Tiny family; GGUF builds exist.
- **Good at:** One of the smallest general tool-calling models with a standard LM runtime (llama.cpp, vLLM, MLX).
- **Weak at:** Custom licence; little independent testing or discussion.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/tiiuae/Falcon-H1-Tiny-Tool-Calling-90M)
- **Popularity:** 17 Hugging Face likes · 2,213 recent downloads · licence on record: other

### FunctionGemma 270M

**neural-model** · by Google · 270M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Gemma Terms of Use (gated) · released 2025-10 · active

- **What it does:** A Gemma 3 270M variant trained specifically for function calling with Gemma's tool-definition format; Google's own example is fine-tuning on a 'Mobile Actions' dataset. LiteRT, GGUF (unsloth, ggml-org), ONNX and Ollama builds exist.
- **Good at:** The default small tool-calling base: solid after fine-tuning for a fixed tool set, with a big community of recipes (Home Assistant, Android, mobile actions).
- **Weak at:** Out of the box it is unreliable; the tool format is baked in, so changing the schema style pushes it off distribution; people ask for a 0.5-1B sibling.
- **What people say:** On HN a commenter was wary of letting a model that is still wrong a noticeable share of the time (even after tuning) call tools on their own system; others asked about n8n and command-line use. On the Hub, users asked for a 1B-it version and asked how to fine-tune for a structured final answer, with replies that tool calling is learned behaviour conditioned on the exact definition format.
- **Links:** [Hugging Face](https://huggingface.co/google/functiongemma-270m-it) · [Home](https://blog.google/technology/developers/functiongemma/)
- **Family** (as declared on Hugging Face): others here built on it: [Home LLM (Home-FunctionGemma-270m, Home-Llama-3.2-3B)](../ecosystems-hubs-catalogs/home-assistant-add-ons-and-hacs.md#home-llm-home-functiongemma-270m-home-llama-32-3b), [Community tool-calling fine-tunes (distil-labs, Home-FunctionGemma, Qwen3 tool-calling)](../agents-safety/tool-function-calling-small-llms.md#community-tool-calling-fine-tunes-distil-labs-home-functiongemma-qwen3-tool-calling)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46316533) · [2](https://huggingface.co/google/functiongemma-270m-it/discussions/16) · [3](https://huggingface.co/google/functiongemma-270m-it/discussions/20)
- **Popularity:** 1,139 Hugging Face likes · 15,913 recent downloads · licence on record: gemma
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49249984) · [2](https://news.ycombinator.com/item?id=46317511)

### Hammer 2.1 (0.5B / 1.5B)

**neural-model** · by MadeAgents · 0.5B and 1.5B (also 3B, 7B) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: CC-BY-NC-4.0 for 2.1 (Hammer 2.0 0.5B was CC-BY-4.0) · released 2024-12 · maintained

- **What it does:** Small function-calling models trained with function masking to cut hallucinated parameter names, with an ExecuTorch export for phones from Software Mansion.
- **Good at:** On-device function calling with a 0.5B model; phone-ready ExecuTorch build.
- **Weak at:** 2.1 is non-commercial; sparse community.
- **What people say:** A HN commenter pointed to the Hammer2.1 1.5B and 3B models as strong small function-calling options for their size.
- **Links:** [Hugging Face](https://huggingface.co/MadeAgents/Hammer2.1-0.5b)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Coder-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43465596)
- **Popularity:** 6 Hugging Face likes · 576 recent downloads · licence on record: cc-by-nc-4.0

### Home-FunctionGemma-270m and distil-home-assistant-functiongemma

**neural-model** · by acon96 (Home-LLM) and Distil Labs · 270M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Gemma Terms of Use (Home-FunctionGemma); Apache-2.0 declared on the Distil Labs card (derived from a Gemma model, so check the Gemma terms) · released 2025-12 · active

- **What it does:** FunctionGemma fine-tunes for smart-home control. Home-FunctionGemma-270m is trained on the Home Assistant Requests V2 dataset for the Assist API and basic questions about the home state and is quantised for Raspberry Pis; the Distil Labs model distils a 120B teacher into a multi-turn intent-and-slot model for a smart-home controller.
- **Good at:** Local, GPU-free Home Assistant control with a tiny model; the Distil Labs card reports it beating its own teacher on its test set after tuning.
- **Weak at:** Only as good as the tool set and data you train on; Distil Labs' numbers are self-reported on its own eval.
- **What people say:** Home Assistant users on HN keep asking for exactly this kind of model; one commenter wanted to fine-tune for Home Assistant but lacked synthetic data.
- **Links:** [Hugging Face](https://huggingface.co/acon96/Home-FunctionGemma-270m) · [Repo](https://github.com/acon96/home-llm)
- **Family** (as declared on Hugging Face): fine-tuned from [FunctionGemma 270M](../agents-safety/tool-function-calling-small-llms.md#functiongemma-270m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46316533)
- **Popularity:** 1,509 GitHub stars · 12 Hugging Face likes · 1,935 recent downloads · licence on record: gemma
- **How it works, from the project's page** (picked by a model, not rewritten): “The model is able to control devices in the user's house via the "Assist" API, as well as perform basic question answering about the provided home's state.” [source](https://huggingface.co/acon96/Home-FunctionGemma-270m)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model is able to control devices in the user's house via the "Assist" API, as well as perform basic question answering about the provided home's state.” [source](https://huggingface.co/acon96/Home-FunctionGemma-270m)

### Jan-v1-edge

**neural-model** · by Menlo Research (Jan) · 1.7B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** A Qwen3-1.7B-based agentic model tuned for web-search tool use inside the Jan desktop app; the Jan-nano 4B sibling drew attention for MCP use.
- **Good at:** Search-and-answer agent loops on laptops.
- **Weak at:** Above the tiny tier; Qwen-derived limits.
- **What people say:** The Jan-nano 4B launch on HN made large claims about beating very large models with MCP tools; little independent evidence was reported.
- **Links:** [Hugging Face](https://huggingface.co/menlo/Jan-v1-edge)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44296141)
- **Popularity:** 37 Hugging Face likes · 71 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Jan-v1-edge is a lightweight agentic model built for fast, reliable on-device execution.” [source](https://huggingface.co/menlo/Jan-v1-edge)

### LFM2-350M-Extract

**neural-model** · by Liquid AI · 354M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, npu · licence: LFM Open License (custom) · released 2026-03 · active

- **What it does:** A fine-tune of LFM2-350M specialised for pulling structured data out of text, usable as a tiny extraction endpoint.
- **Good at:** Structured extraction on CPU or phone at under half a gigabyte.
- **Weak at:** Custom licence; narrow task.
- **Research note (no link, unverified):** About 32K Hub downloads and 92 likes.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2-350M-Extract)
- **Family** (as declared on Hugging Face): fine-tuned from [LFM2-350M / LFM2-700M](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#lfm2-350m--lfm2-700m)
- **Popularity:** 92 Hugging Face likes · 2,478 recent downloads · licence on record: other

### LFM2.5 230M / 350M and LFM2-1.2B-Tool

**neural-model** · by Liquid AI · 230M, 350M, 1.2B params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, npu · licence: LFM Open License v1.0 (custom; free below US$10M annual revenue) · released 2025-09 · active

- **What it does:** Liquid's on-device models are RL-tuned for agentic tool use and data extraction; there is a dedicated 1.2B Tool variant and an LFM2-350M-Extract extraction model.
- **Good at:** Tool use and extraction on phone and Raspberry Pi hardware at low memory.
- **Weak at:** Custom licence; community tool-call fine-tunes have had to fix chat templates that did not render assistant tool_calls.
- **What people say:** Hub pull requests show people fixing the chat template to render assistant tool calls, a typical sign of integration friction; broader sentiment on LFM is mixed.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2-1.2B-Tool)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2-1.2B](https://huggingface.co/LiquidAI/LFM2-1.2B)
- **Discussion:** [1](https://huggingface.co/LiquidAI/LFM2.5-350M/discussions) · [2](https://news.ycombinator.com/item?id=49173107)
- **Popularity:** 123 Hugging Face likes · 678 recent downloads · licence on record: other

### Needle 3

**neural-model** · by Cactus Compute · 29M-121M (2 to 20 layers, pick a subnetwork) params · needs about 30 MB of memory (estimate) · runs on cpu, phone, browser, mcu, apple, nvidia · licence: Apache-2.0 (per the Hugging Face card; the product page does not state one) · released 2026-09 · active

- **What it does:** A foundation model for tool calling, schema-constrained structured extraction and text embeddings, shipped as an 8-29 MB binary with a sub-1 MB engine for Apple, Android, Linux (x86, ARM, RISC-V), Windows, WASM and microcontrollers. Returns one JSON object per turn including a confidence score; LoRA fine-tuning and 4-bit export are supported.
- **Good at:** Smallest-footprint function calling across the widest device list; calibrated confidence for act-or-escalate decisions; empty result when no tool fits.
- **Weak at:** Trades general chat for tool use; users report it gets confused beyond roughly ten tools and mishandles indirect phrasing; a 'triggers' tool always fires, so you must use the confidence gate.
- **What people say:** The HN launch thread (236 points) includes testers whose smart-home queries ('more light', 'both doors locked') did not work, one that turned the thermostat down for 'it's too cold', a jokey 230 degree Celsius kitchen command executed with 0.9 confidence, others who found it works for up to 10 tools, and a commenter who argues the dataset matters more than the architecture.
- **Links:** [Hugging Face](https://huggingface.co/Cactus-Compute/needle3) · [Repo](https://github.com/cactus-compute/needle) · [Home](https://cactuscompute.com/needle)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49748553)
- **Popularity:** 14 GitHub stars · 429 Hugging Face likes · 203,445 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49760514) · [2](https://news.ycombinator.com/item?id=49757531)

### xLAM-2 1B / 3B function-calling

**neural-model** · by Salesforce AI Research · 1B-class (1.5B incl. embeddings), 3B, 8B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial) · released 2025-03 · maintained

- **What it does:** Function-calling-tuned models trained on APIGen-MT multi-turn data; GGUF builds and the earlier xLAM-1b-fc-r (2024) exist.
- **Good at:** Strong research-grade function calling at 1-3B.
- **Weak at:** Non-commercial licence blocks product use; larger than the 270M specialists.
- **Research note (no link, unverified):** Frequently used as the comparison point in small tool-calling work; the non-commercial licence is the common complaint.
- **Links:** [Hugging Face](https://huggingface.co/Salesforce/xLAM-2-1b-fc-r)
- **Popularity:** 15 Hugging Face likes · 3,385 recent downloads · licence on record: cc-by-nc-4.0

### Needle (v1, 26-30M)

**neural-model** · by Cactus Compute · 26M-30M params · needs about 50 MB of memory (estimate) · runs on cpu, apple, nvidia · licence: MIT · released 2026-03 · superseded

- **What it does:** The first Needle: Gemini's tool-calling behaviour distilled into a ~30M parameter model (JAX checkpoint) with training code.
- **Good at:** A tiny open reference for tool-calling distillation and the starting point of the Needle line.
- **Weak at:** Training data was distilled from a Gemini API, which commenters flagged as a possible terms-of-service problem; early install issues (a missing tokenizer dataset, container errors on CPU).
- **What people say:** The 776-point HN thread is enthusiastic about use as a natural-language command parser and as a Home Assistant or Siri-like front end, while one commenter warns that distilling Gemini violates Google's terms and others asked what happens when no tool matches.
- **Links:** [Hugging Face](https://huggingface.co/Cactus-Compute/needle) · [Repo](https://github.com/cactus-compute/needle)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48111896)
- **Popularity:** 14 GitHub stars · 346 Hugging Face likes · 306 recent downloads · licence on record: mit

### Needle 2

**neural-model** · by Cactus Compute · 45M params · needs about 30 MB of memory (estimate) · runs on cpu, phone, browser, mcu, apple · licence: Apache-2.0 · released 2026-07 · superseded

- **What it does:** A 45M tool-calling model compressed to 2 bits and baked into a 14 MB single-file engine that runs a full session in about 28 MB of RAM, with a byte-level grammar compiled from your tool schemas, a learned confidence head, a built-in tool-retrieval head (top five of a large catalogue) and a 256-token sliding window.
- **Good at:** Fitting on ESP32-class hardware; someone reported it running on an ESP32-S3 in about 11 MB.
- **Weak at:** Web-demo testers found it acts on nonsense queries and fails trivial maths with no tool ('completely useless' for a calculator); now succeeded by Needle 3.
- **What people say:** The HN thread (537 points) is a mix of delight at the size and complaints that the web demo guessed tools for gibberish, with ideas about pairing it with wake-word and speech pipelines on a Pi 5 and running it in a 32 MiB micro-VM.
- **Links:** [Hugging Face](https://huggingface.co/Cactus-Compute/needle2) · [Home](https://cactuscompute.com/needle)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49246804)
- **Popularity:** 340 Hugging Face likes · 2,012 recent downloads · licence on record: apache-2.0

### Octopus v2

**neural-model** · by NexaAI · 2B (2.5B incl. embeddings) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-03 · superseded

- **What it does:** A Gemma-2B model that turns a request into a single functional-token call for Android system APIs, designed for phone latency.
- **Good at:** Historical reference for functional-token tool calling on-device.
- **Weak at:** Non-commercial and superseded by FunctionGemma and the Needle line.
- **Research note (no link, unverified):** Popular on release (hundreds of likes) but largely forgotten now.
- **Links:** [Hugging Face](https://huggingface.co/NexaAI/Octopus-v2)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-2b](https://huggingface.co/google/gemma-2b)
- **Popularity:** 891 Hugging Face likes · 660 recent downloads · licence on record: cc-by-nc-4.0

### Tiny-Agent-a (0.5B / 1.5B / 3B)

**neural-model** · by Dria · 0.5B, 1.5B, 3B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (0.5B and 1.5B); 'other' for 3B · released 2025-02 · stale

- **What it does:** Qwen2.5-based small agent models tuned for function calling and agentic use, from Dria.
- **Good at:** Permissively licensed small function-callers at 0.5B and 1.5B.
- **Weak at:** Little maintenance since early 2025.
- **Research note (no link, unverified):** Low adoption.
- **Links:** [Hugging Face](https://huggingface.co/driaforall/Tiny-Agent-a-0.5B)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen2.5-Coder-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct)
- **Popularity:** 11 Hugging Face likes · 577 recent downloads · licence on record: apache-2.0

### TinyAgent 1.1B

**neural-model** · by Berkeley AI Research (SqueezeAILab) · 1.1B (also 7B) params · needs about 0.7 GB of memory (estimate) · runs on cpu, apple, nvidia · licence: not stated on the model card · released 2024-05 · stale

- **What it does:** A research project showing that a small model fine-tuned on synthetic data can orchestrate a handful of Mac apps via function calling; GGUF builds exist.
- **Good at:** A clear reference recipe for tiny function-calling with synthetic data.
- **Weak at:** Research code; stale since 2024; no stated licence.
- **Research note (no link, unverified):** Mostly cited in later papers on small tool callers.
- **Links:** [Hugging Face](https://huggingface.co/squeeze-ai-lab/TinyAgent-1.1B)
- **Popularity:** 22 Hugging Face likes · 30 recent downloads

## Where to watch

- Cactus-Compute, google (FunctionGemma), tiiuae, LiquidAI, Salesforce, distil-labs, acon96 on Hugging Face
- Home Assistant community forum (conversation agents)
- r/LocalLLaMA and r/homeassistant
- BFCL-style function-calling leaderboards (read for names only)
- Hacker News Show HN posts
