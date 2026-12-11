# General-purpose 32 GB-class LLMs (20-36B, quantized to fit 24-28 GB)

*Family: [General-purpose local LLMs](README.md) · 17 entries · maturity: moving-fast · researched 2026-12-10*

Runs general chat, writing, coding help and reasoning in a 20 to 36 billion parameter model quantised to fit a 24 GB to 32 GB machine.

**Uses:** Long-form drafting and editing on a 24 GB GPU or a 32 GB unified-memory machine; Reviewing and explaining source code from a local repository; Multi-step analysis of long documents with a local model; Reasoning over maths or planning tasks in a thinking mode; Private question answering over an internal document store

## State of play

This band is where mixture-of-experts models give the most capability per gigabyte: Qwen3-30B-A3B activates about 3 billion parameters per token, and its 4-bit GGUF file is about 18.6 GB. Dense models such as Qwen3-32B, OLMo 3.1 32B and Seed-OSS-36B fit as 4-bit builds of roughly 19 to 22 GB, which leaves little room for a long context on a 24 GB card. gpt-oss-20b ships natively quantised, and its 4-bit file is about 11.6 GB, so it is the lightest option here. Mistral Small 3.2 and Magistral Small (24B) are dense models at about 14 GB and are common choices for chat and reasoning. Gemma 3 27B is still used but has been succeeded in its family by Gemma 4. Several reasoning variants write long traces, which raise runtime token counts and memory use.

## What's still missing

Footprints here are weights only: the context cache and runtime overhead add memory on top, so a 24 GB card has limited headroom with the 19 to 22 GB files. The Nemotron 3 Nano file size could not be read from the Hub, so its footprint is recorded as unknown. Licence traps: the NVIDIA Open Model License and the EXAONE AI Model License are custom terms with use conditions, Gemma 3 uses the Gemma Terms of Use, and most other entries are Apache-2.0 or MIT. Reasoning models can produce very long answers, which makes local responses slow on modest hardware.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [EXAONE 4.0 32B](#exaone-40-32b) | neural-model | 19.3 GB | 32 GB class | cpu, nvidia, amd, apple | EXAONE AI Model License (custom; not an OSI licence) | maintained |
| [GLM-4-32B-0414](#glm-4-32b-0414) | neural-model | 19.7 GB | 32 GB class | cpu, nvidia, amd, apple | MIT | maintained |
| [gpt-oss-20b](#gpt-oss-20b) | neural-model | 11.6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (with OpenAI usage policy) | active |
| [Magistral Small 2509](#magistral-small-2509) | neural-model | 14.3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Mistral Small 3.2 24B Instruct 2506](#mistral-small-32-24b-instruct-2506) | neural-model | 14.3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [NVIDIA Nemotron 3 Nano 30B-A3B](#nvidia-nemotron-3-nano-30b-a3b) | neural-model | ? | ? | cpu, nvidia, amd, apple | NVIDIA Nemotron Open Model License | active |
| [OLMo 3 32B Think](#olmo-3-32b-think) | neural-model | 19.5 GB | 32 GB class | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [OLMo 3.1 32B Instruct](#olmo-31-32b-instruct) | neural-model | 19.5 GB | 32 GB class | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Qwen3-30B-A3B](#qwen3-30b-a3b) | neural-model | 18.6 GB | 32 GB class | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Qwen3-30B-A3B-Instruct-2507](#qwen3-30b-a3b-instruct-2507) | neural-model | 18.6 GB | 32 GB class | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Qwen3-30B-A3B-Thinking-2507](#qwen3-30b-a3b-thinking-2507) | neural-model | 18.6 GB | 32 GB class | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Qwen3-32B](#qwen3-32b) | neural-model | 19.8 GB | 32 GB class | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Seed-OSS-36B-Instruct](#seed-oss-36b-instruct) | neural-model | 21.8 GB | 32 GB class | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Trinity Mini (Arcee AI, 26B MoE)](#trinity-mini-arcee-ai-26b-moe) | neural-model | 15.7 GB | ≤16 GB | cpu, nvidia, amd, apple | OpenMDW-1.1 (per the LICENSE file in the repository; the Hub tag reads other) | maintained |
| [ERNIE-4.5-21B-A3B-PT (Baidu, text MoE)](#ernie-45-21b-a3b-pt-baidu-text-moe) | neural-model | 13.2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |
| [Gemma 3 27B-it](#gemma-3-27b-it) | neural-model | 16.6 GB | 32 GB class | cpu, nvidia, amd, apple | Gemma Terms of Use | superseded |
| [Reka Flash 3 (21B)](#reka-flash-3-21b) | neural-model | 12.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |

## Entries

### EXAONE 4.0 32B

**neural-model** · by LG AI Research · 32B params · needs about 19.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: EXAONE AI Model License (custom; not an OSI licence) · released 2025-07 · maintained

- **What it does:** A 32B bilingual Korean and English model with a hybrid reasoning mode.
- **Good at:** Korean and English chat and reasoning in a 24 GB-class size.
- **Weak at:** Custom licence with use conditions; check the current licence text before commercial use.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-32B)
- **Family** (as declared on Hugging Face): others here built on it: [EXAONE 4.0.1 32B (Q4_K_M)](../mid-size-single-job-llms/multilingual-small-chat.md#exaone-401-32b-q4_k_m)

### GLM-4-32B-0414

**neural-model** · by Zhipu AI (Z.ai) · 32.6B params · needs about 19.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-04 · maintained

- **What it does:** A 32B dense bilingual chat and coding model from Z.ai.
- **Good at:** MIT licence and strong general chat and code writing in a 24 GB-class size.
- **Weak at:** Dense 32B model; newer Z.ai releases in this list are mixture-of-experts.
- **What people say:** One commenter reports that a different-sized version of this model ran in LM Studio on a 64 GB M2 Max MacBook Pro, and says a particular build may not work on Apple chips.
- **Links:** [Hugging Face](https://huggingface.co/zai-org/GLM-4-32B-0414)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45352292)
- **Popularity:** 488 Hugging Face likes · 12,515 recent downloads · licence on record: mit

### gpt-oss-20b

**neural-model** · by OpenAI · 20.9B mixture of experts (3.6B active) params · needs about 11.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (with OpenAI usage policy) · released 2025-08 · active

- **What it does:** An open-weight mixture-of-experts model with adjustable reasoning effort, released by OpenAI.
- **Good at:** Light memory use for the class; runs on a 16 GB machine with the weights alone.
- **Weak at:** Usage policy applies on top of Apache-2.0; output style differs from other open chat models.
- **What people say:** Two 2026 threads share self-run agentic coding tests of this model, reporting stronger results on console-app tasks than on GUI (WinForms) tasks when run through Ollama. One thread praises the model as a strong choice for 16 GB consumer cards and asks when a successor will arrive.
- **Links:** [Hugging Face](https://huggingface.co/openai/gpt-oss-20b)
- **Family** (as declared on Hugging Face): others here built on it: [gpt-oss-safeguard-20b](../agents-safety/safety-and-content-moderation-guards.md#gpt-oss-safeguard-20b)
- **Discussion:** [1](https://huggingface.co/openai/gpt-oss-20b/discussions/278) · [2](https://huggingface.co/openai/gpt-oss-20b/discussions/279) · [3](https://huggingface.co/openai/gpt-oss-20b/discussions/265)
- **Popularity:** 5,270 Hugging Face likes · 5,330,788 recent downloads · licence on record: apache-2.0

### Magistral Small 2509

**neural-model** · by Mistral AI · 24B params · needs about 14.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** A 24B reasoning model from Mistral AI built on Mistral Small 3.2.
- **Good at:** Reasoning-style answers under Apache-2.0 at a size that fits a 24 GB card.
- **Weak at:** Reasoning traces add runtime cost; less suited to very short replies.
- **What people say:** One commenter calls Magistral Small 2509 pretty neat for its size, citing its reasoning plus multimodality as helpful where context is unclear.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Magistral-Small-2509)
- **Family** (as declared on Hugging Face): fine-tuned from [Mistral Small 3.2 24B Instruct (vision)](../mid-size-single-job-llms/mid-size-vision-language-models.md#mistral-small-32-24b-instruct-vision)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45642739)
- **Popularity:** 306 Hugging Face likes · 20,553 recent downloads · licence on record: apache-2.0

### Mistral Small 3.2 24B Instruct 2506

**neural-model** · by Mistral AI · 24B params · needs about 14.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** A 24B dense instruction model from Mistral AI with image input in some builds.
- **Good at:** Permissive licence and a dense 24B model that leaves room for context on a 24 GB card.
- **Weak at:** Dense models at this size are slower than the 3B-active mixture-of-experts options.
- **What people say:** Users ask for an AWQ quantization, and a reply says the AWQ tools do not yet support vision models. One thread reports that VRAM use is higher than the prior 3.1 release, needing two H100s instead of one. Other threads cover multi-image chat with different image sizes, which config files to copy from 3.1, and loading in vLLM with the mistral tokenizer mode.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Mistral-Small-3.1-24B-Base-2503](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Base-2503); others here built on it: [Cydonia-24B-v4.3](../mid-size-single-job-llms/creative-writing-and-roleplay.md#cydonia-24b-v43), [Magistral Small 1.2 (2509, vision reasoning)](../mid-size-single-job-llms/mid-size-vision-language-models.md#magistral-small-12-2509-vision-reasoning), [Mistral Small 3.2 24B Instruct (Q8_0)](../documents-text/document-ocr-and-parsing-small-vlms.md#mistral-small-32-24b-instruct-q8_0)
- **Discussion:** [1](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506/discussions/8) · [2](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506/discussions/32) · [3](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506/discussions/14) · [4](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506/discussions/7)
- **Popularity:** 631 Hugging Face likes · 112,298 recent downloads · licence on record: apache-2.0

### NVIDIA Nemotron 3 Nano 30B-A3B

**neural-model** · by NVIDIA · 31.6B mixture of experts (about 3B active) params · memory need unknown · runs on cpu, nvidia, amd, apple · licence: NVIDIA Nemotron Open Model License · released 2025-12 · active

- **What it does:** A mixture-of-experts hybrid model from NVIDIA that activates about 3 billion parameters per token.
- **Good at:** Fast generation for its total size and open weights from a large vendor.
- **Weak at:** No 4-bit file size could be read from the Hub here, so the footprint is unknown; custom licence applies.
- **What people say:** One commenter calls it a very impressive local model that handles tool calling well and works with llama.cpp, VS Code and Roo Code. Another says it is extremely fast on good hardware and quite smart.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46832562) · [2](https://news.ycombinator.com/item?id=46306133)
- **Popularity:** 832 Hugging Face likes · 493,296 recent downloads · licence on record: other

### OLMo 3 32B Think

**neural-model** · by Allen Institute for AI · 32.2B params · needs about 19.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** A 32B reasoning model from the OLMo 3 family.
- **Good at:** Long reasoning traces under Apache-2.0 with open training information.
- **Weak at:** Very long traces are slow; reasoning is not always needed for chat.
- **What people say:** One user running it in LM Studio reports that it claimed to have been developed by OpenAI when asked about itself.
- **Links:** [Hugging Face](https://huggingface.co/allenai/Olmo-3-32B-Think)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46004335)

### OLMo 3.1 32B Instruct

**neural-model** · by Allen Institute for AI · 32.2B params · needs about 19.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** A 32B instruction model in the OLMo 3.1 release with open training details.
- **Good at:** Apache-2.0 licence and transparent training information at a 24 GB-class size.
- **Weak at:** Dense 32B model; heavy at long context on a 24 GB card.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/allenai/Olmo-3.1-32B-Instruct)

### Qwen3-30B-A3B

**neural-model** · by Alibaba Qwen · 30.5B mixture of experts (3.3B active) params · needs about 18.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** A mixture-of-experts Qwen3 model with thinking and direct modes that activates about 3 billion parameters per token.
- **Good at:** Fast generation for its total size; the 4-bit file fits a 24 GB card with room for context.
- **Weak at:** Total weights still need the full memory; quality per token is below a dense 32B model.
- **What people say:** One commenter runs it on an 8 GB M1 MacBook Air, slowly, and expects smaller hardware to keep getting better at this. Another built a PC around an older server GPU with plenty of RAM and calls it awesome.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-30B-A3B)
- **Family** (as declared on Hugging Face): others here built on it: [Qwen3-30B-A3B (Q4_K_M GGUF)](../runtimes-tooling-serving/model-quantisation-formats-and-toolkits-gguf-awq-nncf-autoround-amd-qu.md#qwen3-30b-a3b-q4_k_m-gguf)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50679137) · [2](https://news.ycombinator.com/item?id=50611398)

### Qwen3-30B-A3B-Instruct-2507

**neural-model** · by Alibaba Qwen · 30.5B mixture of experts (3.3B active) params · needs about 18.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** An updated non-thinking Qwen3 mixture-of-experts model from the 2507 release.
- **Good at:** Direct chat and instruction following without long reasoning traces.
- **Weak at:** Not a reasoning model; hard multi-step problems need the Thinking variant.
- **What people say:** One commenter finds it plenty fast for coding work on a laptop-class RTX 5090 with an AWQ 4-bit build. Another tried a Q4 quant for coding and did not find it great, while a third says it is usable but slow on a cheap mini PC.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#qwen3-30b-a3b-instruct-2507-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48566516) · [2](https://news.ycombinator.com/item?id=46537097) · [3](https://news.ycombinator.com/item?id=46526698)
- **Popularity:** 327 Hugging Face likes · 250,136 recent downloads · licence on record: apache-2.0

### Qwen3-30B-A3B-Thinking-2507

**neural-model** · by Alibaba Qwen · 30.5B mixture of experts (3.3B active) params · needs about 18.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** The reasoning-focused 2507 Qwen3 mixture-of-experts model that writes long thinking traces.
- **Good at:** Multi-step maths, planning and code reasoning on a 24 GB card in 4-bit form.
- **Weak at:** Long traces make responses slow; uses many tokens per answer.
- **What people say:** Users report that a 4-bit quant scored low on a benchmark until the maximum output token limit was raised, and discuss whether Unsloth's dynamic quant performs better. One thread reports missing think tags when the jinja chat template is not used, and another reports gibberish output from an IQ4_NL build in llama.cpp on several backends. After a re-upload that removed a think token, the maintainers say other inference engines should work.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-30B-A3B-Thinking-2507-GGUF)
- **Discussion:** [1](https://huggingface.co/unsloth/Qwen3-30B-A3B-Thinking-2507-GGUF/discussions/3) · [2](https://huggingface.co/unsloth/Qwen3-30B-A3B-Thinking-2507-GGUF/discussions/1) · [3](https://huggingface.co/unsloth/Qwen3-30B-A3B-Thinking-2507-GGUF/discussions/2) · [4](https://huggingface.co/unsloth/Qwen3-30B-A3B-Thinking-2507-GGUF/discussions/4)

### Qwen3-32B

**neural-model** · by Alibaba Qwen · 32.8B params · needs about 19.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** A dense 32B Qwen3 model with thinking and direct modes.
- **Good at:** A capable general dense model that fits a 24 GB card in 4-bit form with a short context.
- **Weak at:** Heavy for a 24 GB card at long context; slower per token than the mixture-of-experts sibling.
- **What people say:** One thread reports that a very large prompt was answered by the 30B-A3B model but not by the 32B model, and asks for confirmation. Users ask for GPTQ, AWQ and int8 releases for local hardware. One thread criticizes answers on Chinese political topics as censored.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-32B)
- **Family** (as declared on Hugging Face): others here built on it: [Goedel-Prover-V2-32B (Q4_K_M)](../mid-size-single-job-llms/theorem-proving-lean-4.md#goedel-prover-v2-32b-q4_k_m), [Qwen3-32B (Q4_K_M)](../documents-text/summarization.md#qwen3-32b-q4_k_m), [Qwen3-32B (Q4_K_M GGUF)](../runtimes-tooling-serving/model-quantisation-formats-and-toolkits-gguf-awq-nncf-autoround-amd-qu.md#qwen3-32b-q4_k_m-gguf)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3-32B/discussions/18) · [2](https://huggingface.co/Qwen/Qwen3-32B/discussions/10) · [3](https://huggingface.co/Qwen/Qwen3-32B/discussions/15)

### Seed-OSS-36B-Instruct

**neural-model** · by ByteDance Seed · 36.2B params · needs about 21.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** A 36B dense instruction model with an adjustable thinking budget, released by ByteDance Seed.
- **Good at:** Permissive licence and long-context support in a 36B dense model.
- **Weak at:** At 21.8 GB for the 4-bit file, it leaves the least headroom in this list on a 24 GB card.
- **What people say:** Users ask why the chat template mixes Chinese and English, and a maintainer says the Chinese text is in comments and is intended. Questions ask about the training lineage (a maintainer says Instruct was trained on top of Base), a vLLM error about a marlin_qqq_gemm operator, and where the inference scripts are (in the companion GitHub repository).
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct)
- **Discussion:** [1](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/discussions/8) · [2](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/discussions/17) · [3](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/discussions/4) · [4](https://huggingface.co/ByteDance-Seed/Seed-OSS-36B-Instruct/discussions/27)
- **Popularity:** 506 Hugging Face likes · 51,085 recent downloads · licence on record: apache-2.0

### Trinity Mini (Arcee AI, 26B MoE)

**neural-model** · by Arcee AI · 26B total, about 3B active per token (MoE) params · needs about 15.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: OpenMDW-1.1 (per the LICENSE file in the repository; the Hub tag reads other) · released 2025-12 · maintained

- **What it does:** Arcee AI's 26B mixture-of-experts model with about 3B active parameters, the medium size in its Trinity family of open-weight models. The model card describes it as tuned for reasoning and lists support for English and ten other languages.
- **Good at:** Reasoning and tool-use style prompts on a 24 GB GPU or a 32 GB unified-memory machine, once quantized. The card lists a multilingual range of languages.
- **Weak at:** Full-precision weights are about 52 GB, above the tier, so the footprint figure assumes a 4-bit build. The OpenMDW-1.1 terms should be read before commercial use.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/arcee-ai/Trinity-Mini)

### ERNIE-4.5-21B-A3B-PT (Baidu, text MoE)

**neural-model** · by Baidu · 21.9B total, about 3B active per token (MoE) params · needs about 13.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-06 · stale

- **What it does:** Text mixture-of-experts checkpoint from Baidu's ERNIE 4.5 family with 21B total parameters and about 3B active per token. The model card lists English and Chinese.
- **Good at:** English and Chinese text generation where a model with about 3B active parameters is wanted for speed.
- **Weak at:** Bf16 weights are about 44 GB, above the tier, so a 4-bit build is needed. Text only. The Hub repository was last updated in November 2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/baidu/ERNIE-4.5-21B-A3B-PT)

### Gemma 3 27B-it

**neural-model** · by Google · 27.4B params · needs about 16.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Gemma Terms of Use · released 2025-03 · superseded

- **What it does:** A 27B instruction-tuned Gemma 3 model with image input.
- **Good at:** Mature chat model with broad runtime support.
- **Weak at:** Succeeded by Gemma 4 in this size band; Gemma terms apply and the Hugging Face files are gated.
- **What people say:** Users report vLLM setups that fail with gemma-3-27b-it on multiple GPUs, and one thread reports no output or repeated English output when translating with Gemma 3 12B and 27B on vLLM. Others ask for a status update on a Gemma 4 release, and ask what the it and pt suffixes mean; the answer is that it is instruction-tuned and pt is pretrained.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3-27b-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-3-27b-pt](https://huggingface.co/google/gemma-3-27b-pt); others here built on it: [Gemma 3 27B-it (Q4_K_M)](../long-tail-domains/subtitle-translation-and-matching.md#gemma-3-27b-it-q4_k_m)
- **Discussion:** [1](https://huggingface.co/google/gemma-3-27b-it/discussions/70) · [2](https://huggingface.co/google/gemma-3-27b-it/discussions/100) · [3](https://huggingface.co/google/gemma-3-27b-it/discussions/81) · [4](https://huggingface.co/google/gemma-3-27b-it/discussions/79)
- **Popularity:** 2,081 Hugging Face likes · 194,874 recent downloads · licence on record: gemma

### Reka Flash 3 (21B)

**neural-model** · by Reka AI · 21B dense params · needs about 12.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-03 · stale

- **What it does:** General-purpose reasoning model with 21B parameters, trained from scratch on synthetic and public data for supervised fine-tuning, followed by reinforcement learning. The model card says it is released in a Llama-compatible format.
- **Good at:** Because of the Llama-compatible format, existing Llama-based runtimes can load it without special code. The card positions it for low-latency and on-device deployment.
- **Weak at:** Bf16 weights are about 42 GB, above the tier, so a 4-bit build is needed. The Hub repository has not changed since March 2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/RekaAI/reka-flash-3)

## Where to watch

- Hugging Face model pages of Alibaba Qwen, OpenAI, Mistral AI, AI2, ByteDance Seed, Z.ai, LG AI Research and NVIDIA
- Unsloth and bartowski GGUF repositories, which publish quantised builds for new releases
- llama.cpp release notes for new architectures and mixture-of-experts support
