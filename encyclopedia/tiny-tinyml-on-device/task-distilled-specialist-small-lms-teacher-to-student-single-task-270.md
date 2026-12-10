# Task-distilled specialist small LMs (teacher-to-student single-task 270M-4B models)

*Family: [Tiny, TinyML & on-device](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Takes a large teacher model's behaviour on one narrow task (tool calling, extraction, routing, text-to-SQL) and bakes it into a 26M-4B student that runs locally and does only that job.

**Uses:** on-device tool/function calling for smart-home and phone actions; structured extraction from documents into JSON/XML; routing prompts to the right bigger model; natural-language to SQL on a local database; game NPC dialogue and PII redaction

## State of play

Since mid-2025 the pattern has gone from research to a product category: Google ships Gemma 3 270M and FunctionGemma explicitly as fine-tune bases, Liquid ships task-named 'Nano' checkpoints, and Distil Labs publishes a stream of single-task Qwen3/Gemma students with the synthetic data pipeline described on the card. The smallest end is now a 26M encoder-decoder tool-caller (Needle) that fits in tens of megabytes. Practitioners treat the base model as a cheap commodity and the task data as the asset; a Distil Labs write-up that surfaced on Hacker News concluded Qwen3 bases are the safest default while small Llamas gain the most from tuning. Open problems are reliability on multi-step or ambiguous requests (commenters are wary of 'good but not perfect' tool-call accuracy), licence friction (Gemma terms, custom Liquid and Katanemo licences, non-commercial Hammer weights), and whether distilling from a hosted teacher is allowed by that teacher's terms.

## What's still missing

Few of these have independent, reproducible evaluations; most accuracy claims are by the vendor using its own held-out set. No good open library of ready-made single-task students beyond tool calling, extraction and routing (for example classification, rewriting, summarising under 1B).

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Arch-Function-1.5B](#arch-function-15b) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | Katanemo research licence (custom) | maintained |
| [Arch-Router-1.5B](#arch-router-15b) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | Katanemo research licence (custom; check before commercial use) | active |
| [Distil-Home-Assistant-FunctionGemma](#distil-home-assistant-functiongemma) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 per the model card (base model is under Gemma terms) | active |
| [Distil-NPC family](#distil-npc-family) | neural-model | ? | ? | cpu, nvidia, apple | unknown (repo shows no licence file; check each model card) | maintained |
| [Distil-Qwen3-4B-Text2SQL](#distil-qwen3-4b-text2sql) | neural-model | 2.8 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [FunctionGemma 270M](#functiongemma-270m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone, npu | Gemma terms of use (gated on Hugging Face) | active |
| [Gemma 3 270M (270M-it)](#gemma-3-270m-270m-it) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser, npu | Gemma terms of use (gated on Hugging Face; accept licence to download) | active |
| [LFM2-350M-Extract](#lfm2-350m-extract) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple, phone, npu | LFM Open License v1.0 (custom; read it for commercial limits) | active |
| [Needle (Cactus)](#needle-cactus) | neural-model | 0.1 GB | ≤16 GB | cpu, phone, apple, nvidia | MIT | active |
| [Qwen3-0.6B (as a distillation base)](#qwen3-06b-as-a-distillation-base) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | active |
| [SmolLM2 135M / 360M / 1.7B Instruct (as distillation bases)](#smollm2-135m--360m--17b-instruct-as-distillation-bases) | neural-model | 0.15 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | maintained |
| [Unsloth](#unsloth) | library | 6 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Hammer2.1-0.5b](#hammer21-05b) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | CC-BY-NC-4.0 (non-commercial) | stale |
| [TinyAgent](#tinyagent) | neural-model | 1 GB | ≤16 GB | cpu, apple, nvidia, phone | MIT | stale |

## Entries

### Arch-Function-1.5B

**neural-model** · by Katanemo · 1.5B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Katanemo research licence (custom) · released 2024-09 · maintained

- **What it does:** A 1.5B function-calling model from the same team, used inside their agent proxy for parameter extraction and API calls.
- **Good at:** Structured API-call generation in a small footprint.
- **Weak at:** Little community uptake; larger sibling checkpoints exist.
- **What people say:** A team reply in a discussion says the model can be used directly from Hugging Face, while the surrounding gateway does some local processing such as intent detection.
- **Links:** [Hugging Face](https://huggingface.co/katanemo/Arch-Function-1.5B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Coder-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42187951)
- **Popularity:** 18 Hugging Face likes · 538 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “The models are designed to understand complex function signatures, identify required parameters, and produce accurate function call outputs based on natural language prompts.” [source](https://huggingface.co/katanemo/Arch-Function-1.5B)

### Arch-Router-1.5B

**neural-model** · by Katanemo · 1.5B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Katanemo research licence (custom; check before commercial use) · released 2025-05 · active

- **What it does:** A Qwen2.5-1.5B-based router that reads a prompt and picks a user-defined domain/action policy, so a proxy can send each request to the best model. Powers the Plano (formerly Arch) proxy.
- **Good at:** Policy-based routing with human-readable domain/action labels that you can edit without retraining.
- **Weak at:** Out-of-policy or very long conversations; not a general chat model.
- **What people say:** Described as a 1.5B preference-aligned router that matches prompts to user-defined domains and action types, with a GGUF quantized version available that the team says performs about the same. A pull request adds Anthropic v1/messages API support so it can route Claude Code traffic.
- **Links:** [Hugging Face](https://huggingface.co/katanemo/Arch-Router-1.5B) · [Repo](https://github.com/katanemo/plano) · [Paper](https://arxiv.org/abs/2506.16655)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44437364) · [2](https://news.ycombinator.com/item?id=44601319) · [3](https://github.com/katanemo/plano/pull/558)
- **Popularity:** 7,132 GitHub stars · 287 Hugging Face likes · 183,892 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce a preference-aligned routing framework that guides model selection by matching queries to user-defined domains (e.g., travel) or action types (e.g., image editing) -- offering a practical mechanism to encode preferences in routing decisions.” “Specifically, we introduce Arch-Router, a compact 1.5B model that learns to map queries to domain-action preferences for model routing decisions.” [source](https://huggingface.co/katanemo/Arch-Router-1.5B)

### Distil-Home-Assistant-FunctionGemma

**neural-model** · by Distil Labs · 0.27B params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 per the model card (base model is under Gemma terms) · released 2026-02 · active

- **What it does:** FunctionGemma fine-tuned by distillation from a 120B teacher to turn multi-turn smart-home commands into tool calls (lights, thermostat, locks, scenes, 'intent unclear'). A worked example of the whole teacher-student recipe on a 270M model.
- **Good at:** Narrow, fixed smart-home tool schema with slot extraction and asking for missing values.
- **Weak at:** Anything outside its six-ish tool schema; you must retrain for your own devices.
- **What people say:** The nearest discussion is the FunctionGemma launch thread where users ask how to get synthetic data for home-assistant fine-tunes.
- **Links:** [Hugging Face](https://huggingface.co/distil-labs/distil-home-assistant-functiongemma)
- **Family** (as declared on Hugging Face): quantized from [FunctionGemma 270M](../agents-safety/tool-function-calling-small-llms.md#functiongemma-270m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46316533)
- **Popularity:** 25 Hugging Face likes · 1,003 recent downloads · licence on record: apache-2.0

### Distil-NPC family

**neural-model** · by Distil Labs · unknown (small Gemma/Llama-class bases) params · memory need unknown · runs on cpu, nvidia, apple · licence: unknown (repo shows no licence file; check each model card) · released 2025-10 · maintained

- **What it does:** A set of per-character dialogue models for non-playable characters in games, produced by distilling a larger teacher into small local students. A companion Distil-PII family targets redaction of personal data.
- **Good at:** Staying in character on a fixed persona and setting at low latency.
- **Weak at:** Characters or worlds outside the training persona; long memory.
- **Research note (no link, unverified):** Posted as a Show HN.
- **Links:** [Repo](https://github.com/distil-labs/Distil-NPCs)
- **Popularity:** 9 GitHub stars

### Distil-Qwen3-4B-Text2SQL

**neural-model** · by Distil Labs · 4B params · needs about 2.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Qwen3-4B tuned on teacher-generated data to turn a schema plus a question into one SQL query, small enough to run next to a local database.
- **Good at:** Single-table and simple multi-table question to SQL conversion when given the schema in the prompt.
- **Weak at:** Large unseen schemas, vendor-specific SQL dialect quirks and anything needing multi-step data exploration.
- **What people say:** Distil Labs' own write-up of tuning twelve small bases reported that the Qwen3 family is the best overall base and that small Llamas gain most from tuning; this is vendor-authored, so treat as one data point.
- **Links:** [Hugging Face](https://huggingface.co/distil-labs/Distil-Qwen3-4B-Text2SQL)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-4B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46206325)
- **Popularity:** 13 Hugging Face likes · 42 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A fine-tuned Qwen3-4B model for converting natural language questions into SQL queries.” [source](https://huggingface.co/distil-labs/Distil-Qwen3-4B-Text2SQL)

### FunctionGemma 270M

**neural-model** · by Google · 0.27B params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, npu · licence: Gemma terms of use (gated on Hugging Face) · released 2025-12 · active

- **What it does:** Gemma 3 270M specialised for function calling: given a list of tool definitions and a request, it emits a structured call. Intended as a base to fine-tune on your own tool set; also in the Ollama library.
- **Good at:** Local intent-to-tool-call mapping after fine-tuning on your own tool schema; very low latency.
- **Weak at:** Multi-turn or ambiguous requests untuned; Google itself frames the base as needing task fine-tuning for reliability.
- **What people say:** On Hacker News people asked whether it suits a CLI that calls APIs or a home-assistant setup, and one commenter was wary of an agent with merely 'good' tool-call accuracy touching their system. Others asked how to generate synthetic training data for it.
- **Links:** [Hugging Face](https://huggingface.co/google/functiongemma-270m-it) · [Home](https://blog.google/technology/developers/functiongemma/)
- **Family** (as declared on Hugging Face): others here built on it: [Home LLM (Home-FunctionGemma-270m, Home-Llama-3.2-3B)](../ecosystems-hubs-catalogs/home-assistant-add-ons-and-hacs.md#home-llm-home-functiongemma-270m-home-llama-32-3b), [Community tool-calling fine-tunes (distil-labs, Home-FunctionGemma, Qwen3 tool-calling)](../agents-safety/tool-function-calling-small-llms.md#community-tool-calling-fine-tunes-distil-labs-home-functiongemma-qwen3-tool-calling)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46316533)
- **Popularity:** 1,139 Hugging Face likes · 15,913 recent downloads · licence on record: gemma
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49249984) · [2](https://news.ycombinator.com/item?id=46317511)

### Gemma 3 270M (270M-it)

**neural-model** · by Google · 0.27B params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser, npu · licence: Gemma terms of use (gated on Hugging Face; accept licence to download) · released 2025-08 · active

- **What it does:** A very small instruction-tuned Gemma designed from the start to be fine-tuned for one narrow task rather than used as a general chatbot. Quantized builds are a few hundred MB and QAT checkpoints are published.
- **Good at:** Fast, cheap fine-tuning for classification, extraction and short structured outputs; runs on phones and browsers via ONNX/GGUF.
- **Weak at:** Open-ended chat, world knowledge and reasoning out of the box; it makes things up readily without task tuning.
- **What people say:** Commenters on the launch thread describe it as tiny and extremely fast on a phone but hallucinating wildly on general prompts, and ask for real production fine-tuning examples. A Google team member said it was built to be fine-tuned, not used raw.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3-270m-it) · [Home](https://developers.googleblog.com/en/introducing-gemma-3-270m/)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 3 270M](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#gemma-3-270m); others here built on it: [FoodExtract Gemma-3-270M](../long-tail-domains/ingredient-parsing.md#foodextract-gemma-3-270m), [git-diff-to-commit (Gemma 3 270M)](../mid-size-single-job-llms/commit-message-and-pr-review-models.md#git-diff-to-commit-gemma-3-270m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44902148)
- **Popularity:** 743 Hugging Face likes · 29,902 recent downloads · licence on record: gemma
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50342593) · [2](https://news.ycombinator.com/item?id=48709078) · [3](https://news.ycombinator.com/item?id=50347338)

### LFM2-350M-Extract

**neural-model** · by Liquid AI · 0.35B params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, npu · licence: LFM Open License v1.0 (custom; read it for commercial limits) · released 2025-09 · active

- **What it does:** A hybrid-architecture 350M model tuned to pull fields out of unstructured text (emails, filings, tickets) into JSON, XML or YAML following a schema in the system prompt. One of several single-task 'Liquid Nanos'.
- **Good at:** Schema-driven extraction in nine languages with greedy decoding; tiny enough for phones.
- **Weak at:** Free-form generation, long reasoning; the card says to use temperature 0 and give an explicit schema.
- **Research note (no link, unverified):** A later LFM2.5-350M release post exists on Hacker News with almost no discussion.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2-350M-Extract)
- **Family** (as declared on Hugging Face): fine-tuned from [LFM2-350M / LFM2-700M](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#lfm2-350m--lfm2-700m)
- **Popularity:** 92 Hugging Face likes · 2,478 recent downloads · licence on record: other

### Needle (Cactus)

**neural-model** · by Cactus Compute · 26M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, apple, nvidia · licence: MIT · released 2026-05 · active

- **What it does:** A 26M encoder-decoder 'simple attention network' (no feed-forward layers) distilled from a hosted frontier model's tool calling; takes a query plus a tools JSON and outputs a call. Ships with a local playground and a finetune command.
- **Good at:** Tiny-footprint natural-language to tool-call parsing, finetunable on your own tool list in minutes.
- **Weak at:** Anything except tool-call output; the card lists no explicit limitations. Repo has since moved into the larger cactus project.
- **What people say:** Hacker News readers floated it as a command-line argument parser or Siri-like core and some hit setup errors, including a missing tokenizer dataset and CPU errors in a container. One commenter pointed out that distilling from a hosted API may breach that provider's terms of service.
- **Links:** [Hugging Face](https://huggingface.co/Cactus-Compute/needle) · [Repo](https://github.com/cactus-compute/needle)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48111896)
- **Popularity:** 14 GitHub stars · 346 Hugging Face likes · 306 recent downloads · licence on record: mit

### Qwen3-0.6B (as a distillation base)

**neural-model** · by Alibaba Qwen · 0.6B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** The most downloaded sub-1B base on the Hub and the default student in many distillation pipelines because of its permissive licence and broad tooling support.
- **Good at:** Fine-tuning for a single task with LoRA or full tuning on a laptop GPU.
- **Weak at:** Raw out-of-the-box knowledge at this size.
- **What people say:** Distil Labs' comparison of twelve bases (Hacker News thread) summarised that the Qwen3 family is the best overall choice for tuning; vendor-authored.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-0.6B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base); others here built on it: [LittleLamb 0.3B Tool-Calling](../agents-safety/tool-function-calling-small-llms.md#littlelamb-03b-tool-calling), [NobodyWho](../robotics-games-simulation/npc-dialogue-fine-tunes.md#nobodywho), [Qwen3Guard-Gen (0.6B / 4B / 8B)](../agents-safety/safety-and-content-moderation-guards.md#qwen3guard-gen-06b--4b--8b), [Qwen3Guard-Stream (0.6B / 4B / 8B)](../agents-safety/safety-and-content-moderation-guards.md#qwen3guard-stream-06b--4b--8b), [Skywork-Reward-V2-Qwen3-0.6B](../agents-safety/judges-and-reward-models.md#skywork-reward-v2-qwen3-06b), [Tencent Yuanbao Reranker (0.4B to 8B)](../retrieval-embeddings/rerankers.md#tencent-yuanbao-reranker-04b-to-8b) and 13 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=46206325)
- **Popularity:** 1,843 Hugging Face likes · 12,643,068 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50681419) · [2](https://news.ycombinator.com/item?id=50555403)

### SmolLM2 135M / 360M / 1.7B Instruct (as distillation bases)

**neural-model** · by Hugging Face · 135M-1.7B params · needs about 0.15 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** Fully open small base models (data mixtures published) widely used as fine-tune students and for in-browser demos.
- **Good at:** Fine-tuning for narrow tasks; WebGPU/browser demos; no gating or custom licence.
- **Weak at:** Weaker than Qwen3/Gemma 3 bases of similar size on tool-use after tuning, per vendor comparisons.
- **What people say:** A Hacker News user said they had been using the SmolLM base models for their own fine-tunes because of their quality; the thread was about the SmolLM3 release.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct) · [Repo](https://github.com/huggingface/smollm)
- **Family** (as declared on Hugging Face): quantized from [HuggingFaceTB/SmolLM2-360M](https://huggingface.co/HuggingFaceTB/SmolLM2-360M); others here built on it: [Smollm2-360M-Essay-Scoring](../long-tail-domains/automated-essay-and-short-answer-grading.md#smollm2-360m-essay-scoring), [RS Blender Quick build (SmolLM2-360M)](../mid-size-single-job-llms/blender-bpy-and-3d-scripting-coders.md#rs-blender-quick-build-smollm2-360m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44501413)
- **Popularity:** 3,970 GitHub stars · 253 Hugging Face likes · 227,517 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/huggingface/smollm/issues/34) · [2](https://github.com/huggingface/smollm/issues/109) · [3](https://github.com/huggingface/smollm/issues/108) · [4](https://github.com/huggingface/smollm/issues/60) · [5](https://github.com/huggingface/smollm/issues/5)

### Unsloth

**library** · by Unsloth AI · needs about 6 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2023-11 · active

- **What it does:** A fine-tuning and local-run toolkit (now with a local UI) that makes LoRA/QLoRA and full tuning of 270M-4B models fit on consumer GPUs; publishes quantized GGUF/MLX builds of the small bases above.
- **Good at:** Getting a small student trained on a single consumer GPU with low memory use.
- **Weak at:** It is a trainer, not a teacher-data pipeline; you still need to generate the synthetic task data.
- **What people say:** Users ask how to create embeddings from a 4-bit Unsloth model with LangChain, and one reports the error "LlamaForCausalLM has no attribute max_seq_length" when loading a saved PEFT model for streaming. Other questions cover saving and loading a PEFT model with resized token embeddings, and one reports that save_pretrained_gguf does not find llama.cpp on an Azure VM.
- **Links:** [Repo](https://github.com/unslothai/unsloth)
- **Discussion:** [1](https://stackoverflow.com/questions/78634439) · [2](https://stackoverflow.com/questions/78763914) · [3](https://stackoverflow.com/questions/79633111) · [4](https://stackoverflow.com/questions/79630930)
- **Popularity:** 80,694 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50724576) · [2](https://news.ycombinator.com/item?id=50736824)

### Hammer2.1-0.5b

**neural-model** · by MadeAgents · 0.5B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: CC-BY-NC-4.0 (non-commercial) · released 2024-12 · stale

- **What it does:** A 0.5B function-calling model from a family trained with masking tricks to reduce wrong-argument calls; non-commercial licence limits use.
- **Good at:** Small-footprint tool calling for hobby and research use.
- **Weak at:** Non-commercial licence; low adoption.
- **Research note (no link, unverified):** Very low download count.
- **Links:** [Hugging Face](https://huggingface.co/MadeAgents/Hammer2.1-0.5b)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Coder-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct)
- **Popularity:** 6 Hugging Face likes · 576 recent downloads · licence on record: cc-by-nc-4.0

### TinyAgent

**neural-model** · by Berkeley SqueezeAI Lab · 1.1B and 7B params · needs about 1 GB of memory (estimate) · runs on cpu, apple, nvidia, phone · licence: MIT · released 2024-06 · stale

- **What it does:** A function-calling recipe and small models for on-device agents (originally a Mac-apps assistant) using a tool-retrieval step to keep prompts short. Repo has not been updated since September 2024.
- **Good at:** Showing the end-to-end recipe: synthetic tool-use data, fine-tuning, tool retrieval, quantized deployment.
- **Weak at:** Superseded by newer tool-calling small models (FunctionGemma, Qwen3 tunes).
- **Research note (no link, unverified):** Hacker News posted it in 2024.
- **Links:** [Repo](https://github.com/SqueezeAILab/TinyAgent)
- **Popularity:** 503 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “As a driving application, TinyAgent can interact with various MacOS applications, assisting users with day-to-day tasks such as composing emails, managing contacts, scheduling calendar events, and organizing Zoom meetings.” [source](https://github.com/SqueezeAILab/TinyAgent)

## Where to watch

- Distil Labs on Hugging Face (distil-labs) and its blog
- Google Gemma/FunctionGemma releases
- Liquid AI Nanos collection
- cactus-compute on GitHub
- Katanemo/Plano
- r/LocalLLaMA and Hacker News Show HN posts for 'distilled' tool-calling models
