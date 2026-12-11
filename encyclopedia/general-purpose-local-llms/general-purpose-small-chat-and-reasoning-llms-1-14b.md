# General-purpose small chat and reasoning LLMs (1-14B)

*Family: [General-purpose local LLMs](README.md) · 31 entries · maturity: moving-fast · researched 2026-12-10*

Holds open-ended chat, writing, summarising and step-by-step reasoning in a model small enough for a laptop or desktop.

**Uses:** Drafting and editing emails, notes and short documents offline; Answering questions over pasted text with a local model; Working through maths or logic puzzles in a reasoning mode; Summarising meeting notes or long articles on a single machine; Serving a private chat assistant to a small team on one GPU

## State of play

Several families now cover the 1 to 14 billion parameter range with open weights: Qwen3 and Qwen3.5 (Apache-2.0), Gemma 4 (listed as Apache-2.0 on its Hugging Face card, where Gemma 3 used the Gemma terms), IBM Granite 4.0 (Apache-2.0) and OLMo 3 7B (Apache-2.0). A 4-bit GGUF build of a 4B to 9B model is a few gigabytes and runs on an ordinary laptop, while 12B to 14B builds need roughly 7 to 9 GB. Thinking-capable models such as Qwen3 can switch between a reasoning mode and a direct mode, and Phi-4-reasoning-plus and the DeepSeek-R1 distillations are built around long reasoning traces. Llama 3.1 and 3.2, Gemma 3 and Mistral Nemo are still common but have been succeeded in their families by newer releases. The 1 to 2 billion models (LFM2.5, Qwen3.5 2B, Gemma 4 E2B) trade depth for speed and low memory.

## What's still missing

Licence traps: Llama 3.x uses the Llama Community Licence, which adds an acceptable-use policy and a large-user clause; Gemma 3 uses the Gemma Terms of Use and its Hugging Face files are gated; Ministral 8B is under the Mistral Research Licence, which does not cover commercial use without a separate agreement; LFM2 is under the LFM Open License. Distilled reasoning models carry the MIT label of the distilled weights but also the licence of their base model. Small models still lose accuracy on long multi-step tasks, and long context windows add memory on top of the weights.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Gemma 4 12B-it](#gemma-4-12b-it) | neural-model | 7.1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Gemma 4 E2B-it (GGUF)](#gemma-4-e2b-it-gguf) | neural-model | 3.1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Gemma 4 E4B-it](#gemma-4-e4b-it) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Granite 4.0 H Micro](#granite-40-h-micro) | neural-model | 1.9 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Granite 4.0 Micro](#granite-40-micro) | neural-model | 2.1 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Hermes 4 14B](#hermes-4-14b) | neural-model | 9 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [LFM2-8B-A1B](#lfm2-8b-a1b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | LFM Open License v1.0 | active |
| [LFM2.5-1.2B-Instruct](#lfm25-12b-instruct) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, amd, apple | LFM Open License v1.0 | active |
| [Ling-mini-2.0 (inclusionAI, 16B MoE)](#ling-mini-20-inclusionai-16b-moe) | neural-model | 9.8 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [OLMo 3 7B Instruct](#olmo-3-7b-instruct) | neural-model | 4.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Phi-4-reasoning-plus](#phi-4-reasoning-plus) | neural-model | 9.1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [Qwen3-14B](#qwen3-14b) | neural-model | 9 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Qwen3-4B](#qwen3-4b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Qwen3-8B](#qwen3-8b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Qwen3.5-2B](#qwen35-2b) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Qwen3.5-4B](#qwen35-4b) | neural-model | 2.7 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Qwen3.5-9B](#qwen35-9b) | neural-model | 5.7 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Ring-mini-2.0 (inclusionAI, 16B MoE reasoning)](#ring-mini-20-inclusionai-16b-moe-reasoning) | neural-model | 9.8 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [SmolLM3-3B](#smollm3-3b) | neural-model | 1.9 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [AI21 Jamba Reasoning 3B](#ai21-jamba-reasoning-3b) | neural-model | 7.7 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 per the Hub tag; the model card names the Jamba Open Model License as its licence | stale |
| [Command R7B (Cohere Labs, 8B)](#command-r7b-cohere-labs-8b) | neural-model | 19.3 GB | 32 GB class | cpu, nvidia, amd, apple | CC-BY-NC-4.0 (non-commercial use only; the Hub repository is gated and needs an access request) | stale |
| [DeepSeek-R1-Distill-Qwen-14B](#deepseek-r1-distill-qwen-14b) | neural-model | 9 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT (weights); base model licence also applies | stale |
| [DeepSeek-R1-Distill-Qwen-7B](#deepseek-r1-distill-qwen-7b) | neural-model | 4.7 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT (weights); base model licence also applies | stale |
| [Gemma 3 12B-it](#gemma-3-12b-it) | neural-model | 7.3 GB | ≤16 GB | cpu, nvidia, amd, apple | Gemma Terms of Use | superseded |
| [Gemma 3 4B-it](#gemma-3-4b-it) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Gemma Terms of Use | superseded |
| [Hunyuan-7B-Instruct (Tencent, dense 7B)](#hunyuan-7b-instruct-tencent-dense-7b) | neural-model | 18 GB | 32 GB class | cpu, nvidia, amd, apple | Tencent Hunyuan Community License Agreement (custom licence; it excludes the European Union, the United Kingdom and South Korea) | stale |
| [Llama 3.1 8B Instruct](#llama-31-8b-instruct) | neural-model | 4.9 GB | ≤16 GB | cpu, nvidia, amd, apple | Llama 3.1 Community License | stale |
| [Llama 3.2 3B Instruct](#llama-32-3b-instruct) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Llama 3.2 Community License | stale |
| [Ministral 8B Instruct 2410](#ministral-8b-instruct-2410) | neural-model | 4.9 GB | ≤16 GB | cpu, nvidia, amd, apple | Mistral Research License (MRL-0.1) | stale |
| [Mistral Nemo Instruct 2407](#mistral-nemo-instruct-2407) | neural-model | 7.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |
| [OLMo 2 7B Instruct (1124)](#olmo-2-7b-instruct-1124) | neural-model | 17.5 GB | 32 GB class | cpu, nvidia, amd, apple | Apache-2.0 | superseded |

## Entries

### Gemma 4 12B-it

**neural-model** · by Google · 12B params · needs about 7.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** A 12 billion parameter instruction-tuned Gemma 4 model.
- **Good at:** A mid-size general model that fits a 12 GB or 16 GB card in 4-bit form.
- **Weak at:** Newer architecture; community tooling is still catching up in some runtimes.
- **What people say:** One commenter reports that Gemma 4 12B and its QAT builds sometimes loop despite a repeat penalty, and that the older official chat template worked better than later updated templates. Others run 12B builds with llama.cpp on laptops, one calling the app label for small models too conservative.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-12B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-12B](https://huggingface.co/google/gemma-4-12B); others here built on it: [Gemma-4-12B-it AEON Abliterated (K4 biprojection)](../mid-size-single-job-llms/abliterated-uncensored-builds.md#gemma-4-12b-it-aeon-abliterated-k4-biprojection), [Gemma-4-12B-StyleTune](../mid-size-single-job-llms/creative-writing-and-roleplay.md#gemma-4-12b-styletune), [Gemma 4 12B-it (bf16)](../vision/small-vision-language-models-image-chat.md#gemma-4-12b-it-bf16)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49308155) · [2](https://news.ycombinator.com/item?id=48998371) · [3](https://news.ycombinator.com/item?id=50374705)
- **Popularity:** 1,766 Hugging Face likes · 1,544,483 recent downloads · licence on record: apache-2.0

### Gemma 4 E2B-it (GGUF)

**neural-model** · by Google · E2B (about 5B with per-layer embeddings) params · needs about 3.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** The smallest Gemma 4 instruction model, sized for low-memory devices and computers.
- **Good at:** Very low memory use for chat and short tasks.
- **Weak at:** Limited depth; long-form output is weaker than the larger members.
- **What people say:** One commenter ran the E2B build on a Mac with LiteRT-LM and says it handles image and audio input for a small download. Another says the newer Gemma 4 E2B and E4B look much better than Gemini Nano for on-device use.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48416486) · [2](https://news.ycombinator.com/item?id=47919278)

### Gemma 4 E4B-it

**neural-model** · by Google · E4B (about 8B with per-layer embeddings) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** An instruction-tuned Gemma 4 model with an effective size near 4B, built for on-device use.
- **Good at:** Chat and light multimodal use in a few gigabytes; a small footprint for its class.
- **Weak at:** The effective-parameter design means quality is below a dense model of the same file size.
- **What people say:** One commenter says Gemma 4 E4B QAT ran fast on a GPU but moved to a larger MoE model for better quality, and that the E4B setup is trivial when the GPU is supported. Others use it for photo tagging and headline generation, and one ran it on a Pixel phone through Google's Edge Gallery app and got working code on the first try.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E4B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-E4B](https://huggingface.co/google/gemma-4-E4B); others here built on it: [OpenVINO model hub on Hugging Face (LLMs, Whisper, Kokoro, rerankers as -ov repos)](../ecosystems-hubs-catalogs/intel-geti-and-openvino-open-model-zoo.md#openvino-model-hub-on-hugging-face-llms-whisper-kokoro-rerankers-as--ov-repos), [Gemma-4-E4B Godot (bekoozkan)](../mid-size-single-job-llms/engine-verified-language-coders.md#gemma-4-e4b-godot-bekoozkan), [HeliosLM HDL E4B](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#helioslm-hdl-e4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49744970) · [2](https://news.ycombinator.com/item?id=49267925) · [3](https://news.ycombinator.com/item?id=48197954)
- **Popularity:** 1,984 Hugging Face likes · 3,782,915 recent downloads · licence on record: apache-2.0

### Granite 4.0 H Micro

**neural-model** · by IBM · 3B (hybrid Mamba and transformer) params · needs about 1.9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** A 3B hybrid model from IBM Granite 4.0 that mixes state-space and attention layers.
- **Good at:** Permissive licence, low memory use and lower memory growth on long inputs than a pure transformer of the same size.
- **Weak at:** Small model; hybrid architecture needs a runtime that supports it.
- **What people say:** One thread reports weak German summarization of long inputs with a GGUF Q8 build, including repeated text and answers in English.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-4.0-h-micro)
- **Family** (as declared on Hugging Face): others here built on it: [Sentinel PII Redaction (Granite 4.0 Micro)](../documents-text/pii-detection-and-scrubbing.md#sentinel-pii-redaction-granite-40-micro)
- **Discussion:** [1](https://huggingface.co/ibm-granite/granite-4.0-h-micro/discussions/2)

### Granite 4.0 Micro

**neural-model** · by IBM · 3B params · needs about 2.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** A 3B dense transformer from IBM Granite 4.0.
- **Good at:** Permissive licence and enterprise-oriented instruction following at a small size.
- **Weak at:** Limited depth on open-ended reasoning.
- **What people say:** One thread asks why the model uses the GraniteMoeHybridForCausalLM architecture, since the reporter found that faster inference frameworks such as optimum-nvidia and exllamav2 reject it while plain transformers runs.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-4.0-micro)
- **Discussion:** [1](https://huggingface.co/ibm-granite/granite-4.0-micro/discussions/4)
- **Popularity:** 275 Hugging Face likes · 19,441 recent downloads · licence on record: apache-2.0

### Hermes 4 14B

**neural-model** · by Nous Research · 14B params · needs about 9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** A 14B fine-tune of a Qwen3 base with a hybrid reasoning style and a focus on steerable chat.
- **Good at:** Steerable instruction following and tool use under Apache-2.0.
- **Weak at:** Fine-tune of a base model, so inherits that model's limits; quality depends on the system prompt.
- **What people say:** One thread questions the refusal behavior, arguing that the card's claims about not refusing prompts do not match the model's behavior, and questions the benchmark the card uses. Other threads ask whether a 30B-A3B version is planned and whether a coder variant will be released; one reports repeated text in generated code.
- **Links:** [Hugging Face](https://huggingface.co/NousResearch/Hermes-4-14B)
- **Discussion:** [1](https://huggingface.co/NousResearch/Hermes-4-14B/discussions/4) · [2](https://huggingface.co/NousResearch/Hermes-4-14B/discussions/2) · [3](https://huggingface.co/NousResearch/Hermes-4-14B/discussions/1)

### LFM2-8B-A1B

**neural-model** · by Liquid AI · 8.3B mixture of experts (about 1B active) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: LFM Open License v1.0 · released 2025-10 · active

- **What it does:** A mixture-of-experts model that activates about 1 billion parameters per token.
- **Good at:** Fast token generation for its total size on CPU-class hardware.
- **Weak at:** Custom licence with use conditions; check the licence text before commercial use.
- **What people say:** One commenter liked LFM2-8B-A1B for its speed on CPU and integrated GPU, and found it good enough for simple offline coding suggestions.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2-8B-A1B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47984754)

### LFM2.5-1.2B-Instruct

**neural-model** · by Liquid AI · 1.2B params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: LFM Open License v1.0 · released 2026-01 · active

- **What it does:** A 1.2B instruction model in the LFM2.5 generation for devices with little memory.
- **Good at:** Very small footprint for chat, rewriting and extraction.
- **Weak at:** Limited reasoning depth; custom licence applies.
- **What people say:** One commenter is building a tool on LFM2.5-1.2B-Instruct, runs it on the CPU with reasonable performance, and uses it for small problems.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2.5-1.2B-Base](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base); superseded by [LFM3 family (1.7B, VL-2B, Audio-2B, Omni-2B)](../ecosystems-hubs-catalogs/ollama-library.md#lfm3-family-17b-vl-2b-audio-2b-omni-2b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48545654)
- **Popularity:** 671 Hugging Face likes · 57,676 recent downloads · licence on record: other

### Ling-mini-2.0 (inclusionAI, 16B MoE)

**neural-model** · by inclusionAI · 16B total, about 1.4B activated per token (MoE) params · needs about 9.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-09 · maintained

- **What it does:** Instruction-tuned mixture-of-experts text model from the Ling 2.0 family. The model card gives 16B total parameters with 1.4B activated per input token, and describes training on more than 20T tokens followed by supervised fine-tuning and reinforcement learning.
- **Good at:** General chat and instruction following at the cost of a model with about 1.4B active parameters, once quantized to fit a 16 GB machine.
- **Weak at:** Bf16 weights are about 32 GB, above the tier, so a 4-bit build is needed. The runtime must support the BailingMoeV2 architecture listed in the model configuration.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/inclusionAI/Ling-mini-2.0)

### OLMo 3 7B Instruct

**neural-model** · by Allen Institute for AI · 7.3B params · needs about 4.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** A 7B instruction model in the OLMo 3 family, released with open training details.
- **Good at:** Apache-2.0 licence with published training information; suitable for research and private use.
- **Weak at:** Smaller models in other families are often stronger at chat for their size.
- **What people say:** One thread reports that save_pretrained failed until the generation config included do_sample set to true, and the maintainers say this was fixed.
- **Links:** [Hugging Face](https://huggingface.co/allenai/Olmo-3-7B-Instruct)
- **Discussion:** [1](https://huggingface.co/allenai/Olmo-3-7B-Instruct/discussions/4)

### Phi-4-reasoning-plus

**neural-model** · by Microsoft · 14.7B params · needs about 9.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-04 · maintained

- **What it does:** A 14B reasoning model tuned to produce long, checked reasoning traces before its answer.
- **Good at:** Mathematics and multi-step logic under an MIT licence.
- **Weak at:** Long reasoning output is slow; less suited to casual chat.
- **What people say:** One commenter who published GGUF builds says the chat templates were fixed so the --jinja flag is no longer needed to run it locally.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Phi-4-reasoning-plus)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/phi-4](https://huggingface.co/microsoft/phi-4)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43853410)
- **Popularity:** 349 Hugging Face likes · 8,342 recent downloads · licence on record: mit

### Qwen3-14B

**neural-model** · by Alibaba Qwen · 14B params · needs about 9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** The 14B dense member of Qwen3, with the same thinking and direct modes.
- **Good at:** More depth than the 8B model while still fitting a 12 GB or 16 GB card in 4-bit form.
- **Weak at:** Heavier than the 4B and 8B models; needs room for a long context.
- **What people say:** One commenter reports running Qwen3-14B at a Q3_K_M quant on an RTX 4060 and says it matches what they run locally.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-14B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48148730)

### Qwen3-4B

**neural-model** · by Alibaba Qwen · 4B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** A small dense Qwen3 model with thinking and direct modes.
- **Good at:** Runs on modest hardware and handles everyday chat and simple reasoning.
- **Weak at:** Shallower reasoning than the 8B and 14B models on hard problems.
- **What people say:** One developer says Qwen3-4B is better than expected for a model that small, and says it held up in a meeting where the plan changed midway. Others use it as a frozen text encoder in a small image project and as a local extractor for account balances from PDF statements.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-4B)
- **Family** (as declared on Hugging Face): others here built on it: [Jan-nano and Osmosis-MCP-4B](../agents-safety/tool-function-calling-small-llms.md#jan-nano-and-osmosis-mcp-4b), [OpenHands critic (4B)](../agents-safety/judges-and-reward-models.md#openhands-critic-4b), [Polaris-4B-Preview](../mid-size-single-job-llms/small-math-reasoners.md#polaris-4b-preview), [Pythagoras-Prover 4B](../mid-size-single-job-llms/theorem-proving-lean-4.md#pythagoras-prover-4b), [Skywork-Reward-V2 larger siblings (Qwen3-1.7B/4B/8B, Llama-3.2-1B/3B, Llama-3.1-8B)](../agents-safety/judges-and-reward-models.md#skywork-reward-v2-larger-siblings-qwen3-17b4b8b-llama-32-1b3b-llama-31-8b), [Pollux-4B-Judge (Russian)](../agents-safety/judges-and-reward-models.md#pollux-4b-judge-russian) and 2 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=50722126) · [2](https://news.ycombinator.com/item?id=50746237) · [3](https://news.ycombinator.com/item?id=50080975)

### Qwen3-8B

**neural-model** · by Alibaba Qwen · 8B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** A general dense chat model with a switch between a reasoning mode and a direct answer mode.
- **Good at:** Broad general chat, multilingual use and tool use at a modest memory cost.
- **Weak at:** Long reasoning traces are slow on weak hardware; newer families have since replaced it.
- **What people say:** Two commenters discuss Qwen3-8B as a working model: one uses it to turn natural-language prompts into structured JSON for an image model, and another says the newer Qwen3.5 9B is clearly stronger than Qwen3-8B.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-8B)
- **Family** (as declared on Hugging Face): others here built on it: [SiliconMind-V1 (4B, 7B, 8B)](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#siliconmind-v1-4b-7b-8b), [Goedel-Code-Prover 8B](../mid-size-single-job-llms/theorem-proving-lean-4.md#goedel-code-prover-8b), [Goedel-Prover-V2 8B](../mid-size-single-job-llms/theorem-proving-lean-4.md#goedel-prover-v2-8b), [OVHaiLLM Qwen-Open-Finance-R-8B and Llama-Open-Finance-8B](../mid-size-single-job-llms/finance-llms.md#ovhaillm-qwen-open-finance-r-8b-and-llama-open-finance-8b), [RetroDFM-R-8B](../mid-size-single-job-llms/chemistry-llms.md#retrodfm-r-8b), [PedagogicalRL-Qwen3-8B (LoRA adapter)](../long-tail-domains/tutoring-and-question-generation.md#pedagogicalrl-qwen3-8b-lora-adapter) and 10 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=49041672) · [2](https://news.ycombinator.com/item?id=50146572)

### Qwen3.5-2B

**neural-model** · by Alibaba Qwen · 2.3B params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** A very small Qwen3.5 model for low-memory machines.
- **Good at:** Light tasks such as rewriting, classification and short answers on modest hardware.
- **Weak at:** Weak on complex reasoning and long answers.
- **What people say:** One developer training Qwen3.5-2B reports that on short prompts it spends much of its thinking budget repeating the question with boilerplate, and that it sometimes loops. Another uses it as the base for training experiments.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base); others here built on it: [RynnBrain 1.1 (2B and 9B)](../robotics-games-simulation/embodied-reasoning-drone-and-driving-scene-vlms-robobrain-rynnbrain-ua.md#rynnbrain-11-2b-and-9b), [GameScaling and GameDojo (THUSI-Lab)](../robotics-games-simulation/game-playing-and-npc-agents.md#gamescaling-and-gamedojo-thusi-lab), [FRIDA-Embeddings-V2-2B](../retrieval-embeddings/language-specific-retrieval-models.md#frida-embeddings-v2-2b), [BrailleQwen-2B](../long-tail-domains/braille-ocr.md#brailleqwen-2b), [MiniCPM-OCR Jev](../documents-text/document-ocr-and-parsing-small-vlms.md#minicpm-ocr-jev)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50344366) · [2](https://news.ycombinator.com/item?id=50355108)
- **Popularity:** 500 Hugging Face likes · 4,854,633 recent downloads · licence on record: apache-2.0

### Qwen3.5-4B

**neural-model** · by Alibaba Qwen · 4.7B params · needs about 2.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** A small Qwen3.5 chat model for laptops.
- **Good at:** Fast everyday chat in a few gigabytes of memory.
- **Weak at:** Limited depth on long, multi-step problems.
- **What people say:** One developer building a local macOS grammar checker reports that Qwen3.5 4B ranked among the stronger local options in their own tests, behind cloud models.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-4B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base); others here built on it: [Qwen3.5-4B-SFT-decompiler-O0 (community fine-tune)](../security-ops/neural-decompilation.md#qwen35-4b-sft-decompiler-o0-community-fine-tune), [EnAmouur Qwen3.5-4B BetterNote v1 (French meeting notes)](../documents-text/summarization.md#enamouur-qwen35-4b-betternote-v1-french-meeting-notes), [qwen3.5-4b-memory-v2 (ZeroMem)](../agents-safety/memory-extraction-and-query-expansion.md#qwen35-4b-memory-v2-zeromem), [chart2table-qwen3.5-4b-v1](../documents-text/chart-and-figure-to-data-table.md#chart2table-qwen35-4b-v1), [Transliteration 2.0 (UnimeType)](../documents-text/transliteration-romanisation-and-diacritic-restoration.md#transliteration-20-unimetype), [DR-Tulu2-4B](../agents-safety/memory-extraction-and-query-expansion.md#dr-tulu2-4b) and 15 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=50721767)
- **Popularity:** 1,276 Hugging Face likes · 3,014,678 recent downloads · licence on record: apache-2.0

### Qwen3.5-9B

**neural-model** · by Alibaba Qwen · 9.7B params · needs about 5.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** A newer dense Qwen3.5 chat model in the 9B size.
- **Good at:** Current general chat and reasoning in a single-GPU size; GGUF builds are widely available.
- **Weak at:** Newer architecture, so runtime support can lag behind older Qwen3 models.
- **What people say:** One commenter was impressed by non-coding use of a quantized Qwen3.5-9B on a consumer GPU. Another reports that on a laptop NPU its quality is well below frontier models and results cannot be fully trusted, though the slow speed felt acceptable. A third used it as the base for training a decision model.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-9B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-9B-Base](https://huggingface.co/Qwen/Qwen3.5-9B-Base); others here built on it: [scadcoder-qwen3.5-9b](../long-tail-domains/text-to-cad.md#scadcoder-qwen35-9b), [Estragon-9B](../mid-size-single-job-llms/engine-verified-language-coders.md#estragon-9b), [CaptchaKraken v1.2](../security-ops/captcha-and-visual-challenge-solving-threat-model-beside-bot-defence.md#captchakraken-v12), [Clairic-flash](../documents-text/receipt-and-invoice-extraction-to-json.md#clairic-flash), [Cloudflare Clef Flash (9B)](../agents-safety/decision-pick-one-of-n-encoders.md#cloudflare-clef-flash-9b), [Lumine 2](../robotics-games-simulation/game-playing-and-npc-agents.md#lumine-2) and 10 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=50514378) · [2](https://news.ycombinator.com/item?id=50604696) · [3](https://news.ycombinator.com/item?id=50443570)
- **Popularity:** 2,390 Hugging Face likes · 5,354,462 recent downloads · licence on record: apache-2.0

### Ring-mini-2.0 (inclusionAI, 16B MoE reasoning)

**neural-model** · by inclusionAI · 16B total, about 1.4B activated per token (MoE) params · needs about 9.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-09 · maintained

- **What it does:** Reasoning-oriented sibling of Ling-mini-2.0, built on the Ling 2.0 architecture and further trained with long chain-of-thought supervised fine-tuning and reinforcement learning. The model card names logical reasoning, code and mathematics as its focus, with a 128K context window.
- **Good at:** Multi-step reasoning, code and maths prompts on modest hardware, given the small active parameter count.
- **Weak at:** Reasoning traces make responses long, so latency is higher than for a chat model of the same size. Bf16 weights are about 32 GB, so a 4-bit build is needed. The runtime must support the BailingMoeV2 architecture.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/inclusionAI/Ring-mini-2.0)

### SmolLM3-3B

**neural-model** · by Hugging Face · 3.1B params · needs about 1.9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** A fully open 3B model with a reasoning mode and long context support, from the SmolLM team.
- **Good at:** Permissive licence and a small footprint with long-context support.
- **Weak at:** Smaller than the 7B to 14B models for hard reasoning.
- **What people say:** One commenter reports that the llama.cpp support was still an unmerged pull request, so Homebrew and Ollama builds did not run SmolLM3 at first. Another fixed its chat template issues for llama.cpp and shared a run command.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolLM3-3B)
- **Family** (as declared on Hugging Face): fine-tuned from [HuggingFaceTB/SmolLM3-3B-Base](https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44507822) · [2](https://news.ycombinator.com/item?id=44504715)
- **Popularity:** 1,086 Hugging Face likes · 142,179 recent downloads · licence on record: apache-2.0

### AI21 Jamba Reasoning 3B

**neural-model** · by AI21 Labs · 3.2B hybrid Transformer and Mamba state-space model params · needs about 7.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 per the Hub tag; the model card names the Jamba Open Model License as its licence · released 2025-10 · stale

- **What it does:** Small reasoning model that combines Transformer attention layers with Mamba state-space layers. The model card describes efficient sequence processing and very long context handling.
- **Good at:** Long-context reasoning on small hardware, since the card says the hybrid layout reduces memory overhead.
- **Weak at:** The runtime must support the Jamba hybrid architecture. The Hub repository has not changed since October 2025. Benchmark charts on the card are the vendor's own and were not checked here.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ai21labs/AI21-Jamba-Reasoning-3B)

### Command R7B (Cohere Labs, 8B)

**neural-model** · by Cohere Labs · 8B dense params · needs about 19.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: CC-BY-NC-4.0 (non-commercial use only; the Hub repository is gated and needs an access request) · released 2024-12 · stale

- **What it does:** Dense 8B instruction-tuned text model from Cohere Labs. The Hub configuration names the Cohere2ForCausalLM architecture.
- **Good at:** Compact local text generation at the 8B size, where non-commercial terms are acceptable.
- **Weak at:** Non-commercial licence, and the weights need an access request on Hugging Face. Bf16 weights are about 16 GB, so the footprint figure assumes full precision. The Hub repository was last updated in October 2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/CohereLabs/c4ai-command-r7b-12-2024)

### DeepSeek-R1-Distill-Qwen-14B

**neural-model** · by DeepSeek · 14.8B params · needs about 9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT (weights); base model licence also applies · released 2025-01 · stale

- **What it does:** A 14B model distilled from DeepSeek-R1 reasoning traces onto a Qwen2.5 base.
- **Good at:** Long chain-of-thought reasoning in a single-GPU size.
- **Weak at:** Verbose outputs; older generation compared with Qwen3 and Phi-4 reasoning models.
- **What people say:** One commenter reports that the default 2k context window is too small for coding tasks, so the context length has to be raised manually when running the 14B distill locally.
- **Links:** [Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B)
- **Family** (as declared on Hugging Face): others here built on it: [Fathom-R1-14B](../mid-size-single-job-llms/small-math-reasoners.md#fathom-r1-14b), [R1-Distill-Qwen-14B Roblox Luau](../mid-size-single-job-llms/engine-verified-language-coders.md#r1-distill-qwen-14b-roblox-luau), [DeepCoder-14B-Preview](../mid-size-single-job-llms/competitive-programming-reasoners-14b-and-under-rl-trained.md#deepcoder-14b-preview), [Light-R1-14B-DS](../mid-size-single-job-llms/small-math-reasoners.md#light-r1-14b-ds)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42868616)

### DeepSeek-R1-Distill-Qwen-7B

**neural-model** · by DeepSeek · 7.6B params · needs about 4.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT (weights); base model licence also applies · released 2025-01 · stale

- **What it does:** A 7B model distilled from DeepSeek-R1 reasoning traces onto a Qwen2.5 base.
- **Good at:** Reasoning-style answers on a laptop-class GPU.
- **Weak at:** Verbose outputs and weaker general chat than newer small models.
- **What people say:** One commenter reports a low-cost LoRA fine-tune of this distill. Another runs it through GPT4All on an older Ryzen desktop with 32 GB of RAM and finds answers slow, taking minutes each.
- **Links:** [Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B)
- **Family** (as declared on Hugging Face): others here built on it: [GenPRM (1.5B and 7B)](../agents-safety/answer-verifiers-and-process-reward-models-math-verify-general-verifie.md#genprm-15b-and-7b), [Skywork-OR1 (Math-7B, 7B)](../mid-size-single-job-llms/small-math-reasoners.md#skywork-or1-math-7b-7b), [StepFun-Prover-Preview 7B](../mid-size-single-job-llms/theorem-proving-lean-4.md#stepfun-prover-preview-7b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45428857) · [2](https://news.ycombinator.com/item?id=44130763)

### Gemma 3 12B-it

**neural-model** · by Google · 12B params · needs about 7.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Gemma Terms of Use · released 2025-03 · superseded

- **What it does:** An earlier 12B Gemma 3 instruction model.
- **Good at:** Mid-size chat with broad runtime support.
- **Weak at:** Superseded by Gemma 4 12B; Gemma terms apply.
- **What people say:** One commenter runs the Gemma 3 QAT builds at 4B, 12B and 27B in LM Studio on an M1 Max. Another says Gemma 3 is a good conversationalist that tends to hallucinate, while Qwen3 is smarter but less steerable.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3-12b-it)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44381684) · [2](https://news.ycombinator.com/item?id=44136016)

### Gemma 3 4B-it

**neural-model** · by Google · 4.3B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Gemma Terms of Use · released 2025-03 · superseded

- **What it does:** An earlier small Gemma 3 instruction model with image input.
- **Good at:** Compact chat model with wide runtime support.
- **Weak at:** Succeeded by Gemma 4 in the same size class; licence is the Gemma terms, not an OSI licence.
- **What people say:** Commenters describe Gemma 3 4B as a strong small multimodal model. One runs it on a Jetson Orin Nano and calls it reasonably fast with vision, another says it works well on a 16 GB GPU but slowly on 8 GB, and a third uses the QAT 4-bit build for chat and image recognition in a personal app.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3-4b-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-3-4b-pt](https://huggingface.co/google/gemma-3-4b-pt); others here built on it: [NetraEmbed](../retrieval-embeddings/visual-document-retrieval.md#netraembed), [Nemotron Content Safety Reasoning 4B](../agents-safety/safety-and-content-moderation-guards.md#nemotron-content-safety-reasoning-4b), [gemma-3-4b-it-shell-risk (QLoRA adapter)](../agents-safety/shell-command-risk-classification.md#gemma-3-4b-it-shell-risk-qlora-adapter)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45102882) · [2](https://news.ycombinator.com/item?id=44907983) · [3](https://news.ycombinator.com/item?id=47585050)
- **Popularity:** 1,730 Hugging Face likes · 1,037,991 recent downloads · licence on record: gemma

### Hunyuan-7B-Instruct (Tencent, dense 7B)

**neural-model** · by Tencent · 7.5B dense params · needs about 18 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Tencent Hunyuan Community License Agreement (custom licence; it excludes the European Union, the United Kingdom and South Korea) · released 2025-07 · stale

- **What it does:** Dense instruction-tuned model from Tencent's Hunyuan line, built on the Hunyuan-7B-Pretrain base. The Hub configuration names the HunYuanDenseV1 architecture.
- **Good at:** A single-GPU dense 7B instruction model with a simple architecture for local chat and text tasks.
- **Weak at:** The licence excludes the EU, UK and South Korea and needs its own check before use. The Hub repository has not changed since September 2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hunyuan-7B-Instruct)

### Llama 3.1 8B Instruct

**neural-model** · by Meta · 8B params · needs about 4.9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Llama 3.1 Community License · released 2024-07 · stale

- **What it does:** An 8 billion parameter Llama 3.1 instruction model.
- **Good at:** Mature chat model with the largest ecosystem of fine-tunes and guides.
- **Weak at:** Superseded in most respects by newer 7B to 9B models; the Llama licence applies.
- **What people say:** One commenter argues that small models like Llama 3.1 8B have many real uses, pointing to heavy usage on a hosted model router. Another notes that the Llama 3.1 8B LoRA adapters can run locally, but that Ollama and llama.cpp do not load LoRAs directly, so merging the weights first is the easier route.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct)
- **Family** (as declared on Hugging Face): others here built on it: [BaronLLM (offensive security)](../security-ops/security-domain-and-offensive-security-llms.md#baronllm-offensive-security), [Selene-1-Mini-Llama-3.1-8B](../agents-safety/judges-and-reward-models.md#selene-1-mini-llama-31-8b), [NatureLM-audio](../speech-audio/underwater-and-marine-passive-acoustic-monitoring.md#naturelm-audio), [Llasa-8B (bf16)](../speech-audio/voice-cloning-and-expressive-speech.md#llasa-8b-bf16), [LLaMA-Omni (Llama-3.1-8B-Omni, bf16)](../speech-audio/small-audio-llms-and-speech-to-speech.md#llama-omni-llama-31-8b-omni-bf16), [calme-2.3-legalkit-8b](../mid-size-single-job-llms/legal-llms.md#calme-23-legalkit-8b) and 6 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=47087187) · [2](https://news.ycombinator.com/item?id=44829849)

### Llama 3.2 3B Instruct

**neural-model** · by Meta · 3.2B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Llama 3.2 Community License · released 2024-09 · stale

- **What it does:** A small Llama 3.2 instruction model for on-device chat.
- **Good at:** Compact chat with very wide runtime and fine-tune support.
- **Weak at:** Older model; newer 3B to 4B models in this list are generally stronger for their size. Licence is custom.
- **What people say:** One commenter says Llama 3.2 3B Instruct is overly sensitive to unrelated prompts and suggests uncensored or abliterated variants. They call tiny models of this kind interesting for text processing and storytelling.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43341712)
- **Popularity:** 3,142 Hugging Face likes · 607,488 recent downloads · licence on record: llama3.2

### Ministral 8B Instruct 2410

**neural-model** · by Mistral AI · 8B params · needs about 4.9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Mistral Research License (MRL-0.1) · released 2024-10 · stale

- **What it does:** An 8B edge-oriented instruction model from Mistral AI.
- **Good at:** Compact chat for local use on modest hardware.
- **Weak at:** Research-only licence: commercial use needs a separate agreement with Mistral AI.
- **What people say:** One commenter criticises the licence, saying the 8B weights are limited to research and non-commercial use, and that an email-for-licence arrangement is a bad sign for indie developers.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Ministral-8B-Instruct-2410)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41860918)

### Mistral Nemo Instruct 2407

**neural-model** · by Mistral AI with NVIDIA · 12.2B params · needs about 7.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-07 · stale

- **What it does:** A 12B chat model from Mistral AI, released with NVIDIA, under Apache-2.0.
- **Good at:** Permissive licence and a 12B size that fits a 12 GB card in 4-bit form.
- **Weak at:** Older generation; newer models in the 12B to 14B range are generally preferred.
- **What people say:** Users ask whether the system prompt should go in the last user message, since the model seems confused by it. One thread reports that the chat template fails for user-assistant-user sequences after tool-calling support was added. Others report hosted inference timeouts and a bitsandbytes error when loading a merged model in Colab.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407)
- **Family** (as declared on Hugging Face): others here built on it: [Rocinante-X-12B-v1](../mid-size-single-job-llms/creative-writing-and-roleplay.md#rocinante-x-12b-v1)
- **Discussion:** [1](https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407/discussions/47) · [2](https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407/discussions/83) · [3](https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407/discussions/61) · [4](https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407/discussions/78)

### OLMo 2 7B Instruct (1124)

**neural-model** · by Allen Institute for AI · 7.3B params · needs about 17.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-12 · superseded

- **What it does:** The earlier 7B OLMo 2 instruction model with open training data and code.
- **Good at:** Permissive licence and transparent training documentation.
- **Weak at:** Superseded by OLMo 3; footprint not measured here.
- **What people say:** One thread reports a 'Unrecognized model' ValueError with a specific transformers and torch version, which the reporter found to be an environment problem in the evaluation setup.
- **Links:** [Hugging Face](https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct)
- **Discussion:** [1](https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct/discussions/1)

## Where to watch

- Hugging Face model pages of Qwen, Google, Microsoft, IBM Granite, AI2, Liquid AI and Nous Research
- Unsloth GGUF repositories, which usually publish quantised builds within days of a release
- llama.cpp release notes for new architecture support
