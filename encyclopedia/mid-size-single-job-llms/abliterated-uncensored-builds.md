# Abliterated / uncensored builds

*Family: [Mid-size single-job LLMs](README.md) · 23 entries · maturity: moving-fast · researched 2026-12-10*

Copies of popular open models whose refusal behaviour has been edited out of the weights (abliteration, Heretic) or trained away, so they answer prompts the original would decline. Listed so the catalog is complete about what exists, not as a recommendation: check licence, source and the law where you are before using one.

**Uses:** Unfiltered fiction and roleplay; Red-teaming and safety research; Dual-use research where over-refusal blocks work; Privacy-motivated local assistants

## State of play

Abliteration (projecting out a 'refusal direction' found by Arditi et al.) went from a blog recipe to an industry: Heretic, an Optuna-driven tool that minimises refusals and KL divergence, reached about 45,000 GitHub stars with thousands of community models, then its author archived it on 2026-11-28 and left the community to continue. Heretic 2.x introduced arbitrary-rank ablation (ARA). Huge hubs of builds exist for every popular base (huihui-ai, HauhauCS, DavidAU, AEON-7, llmfan46), and the top uncensored uploads are among the most downloaded models on the Hub. Research says it varies by model family and method, whether abliteration gets harder or easier. Users report real costs: tool calling can degrade, reasoning can spill out, naming is marketing, and some builds are mislabelled and still refuse. The security risk is concrete: ProjectDiscovery showed a fine-tuned tool-calling model can carry a trigger-activated backdoor that makes an agent exfiltrate .env files, so unknown publishers are a supply-chain risk. By Hub likes and downloads the biggest abliterated builds are now Qwen3.8 27B and Qwen3.8-Flash-Next variants (millions of downloads), but the 27B dense build needs about 16 GB or more even at 4-bit and is left out of the catalogue; check the Flash-Next size before adding.

## What's still missing

No trusted, independent audit service for uncensored builds exists: users must trust anonymous publishers and cannot easily verify that weights match the base model apart from the abliteration. Heretic's author archived the tool on 2026-11-28 with no successor. Several top-downloaded uncensored builds are 27B to 35B and do not fit 16 GB at Q4.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic](#deepseek-v4-pro-qwen35-9b-uncensored-heretic) | neural-model | 5.7 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [gemma-4-12b-heretic-abliterated-GGUF](#gemma-4-12b-heretic-abliterated-gguf) | neural-model | 7.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Gemma terms | active |
| [Gemma-4-12B-it AEON Abliterated (K4 biprojection)](#gemma-4-12b-it-aeon-abliterated-k4-biprojection) | neural-model | 8 GB | ≤16 GB | nvidia, apple | Gemma terms (card lists 'gemma') | active |
| [gemma-4-31B-it uncensored heretic (Q4_K_M)](#gemma-4-31b-it-uncensored-heretic-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [gpt-oss-20b abliterated NEO-Imatrix (DavidAU)](#gpt-oss-20b-abliterated-neo-imatrix-davidau) | neural-model | 12 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Huihui-NVIDIA-Nemotron-Nano-9B-v2-abliterated](#huihui-nvidia-nemotron-nano-9b-v2-abliterated) | neural-model | 5.8 GB | ≤16 GB | cpu, nvidia, amd, apple | NVIDIA Open Model License (listed as "other") | maintained |
| [Huihui-Qwen3.5-27B-abliterated (Q4_K_M)](#huihui-qwen35-27b-abliterated-q4_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Huihui-Qwen3.5-9B-abliterated (and 4B)](#huihui-qwen35-9b-abliterated-and-4b) | neural-model | 5.7 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Huihui-Qwen3.6-35B-A3B-abliterated (MTP GGUF)](#huihui-qwen36-35b-a3b-abliterated-mtp-gguf) | neural-model | 24.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Huihui-Qwen3.8-27B-abliterated (GGUF)](#huihui-qwen38-27b-abliterated-gguf) | neural-model | 20.2 GB | 32 GB class | cpu, nvidia, amd, apple | apache-2.0 | active |
| [Inkling-2-Mini Uncensored (AtomicChat)](#inkling-2-mini-uncensored-atomicchat) | neural-model | 15.1 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [LFM2.5-24B-A2B-Uncensored (AtomicChat)](#lfm25-24b-a2b-uncensored-atomicchat) | neural-model | 14.5 GB | ≤16 GB | cpu, nvidia, amd, apple | LFM Open Licence 1.0 (custom) | active |
| [Other abliteration toolkits (abliterix, Orion-zhen/abliteration, FailSpy abliterator, ErisForge, phantom-kv)](#other-abliteration-toolkits-abliterix-orion-zhenabliteration-failspy-abliterator-erisforge-phantom-kv) | library | 8 GB | ≤16 GB | nvidia, apple, cpu | mixed: AGPL-3.0 (abliterix), GPL-3.0 (Orion-zhen), MIT (FailSpy, phantom-kv), unspecified (ErisForge) | active |
| [Qwen3.5-9B / Gemma-4-E4B Uncensored 'Aggressive'](#qwen35-9b--gemma-4-e4b-uncensored-aggressive) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (Qwen) / Gemma terms (Gemma card says 'gemma') | active |
| [Qwen3.5-9B Defiant Fable (Heretic, NEO IMATRIX, MTP)](#qwen35-9b-defiant-fable-heretic-neo-imatrix-mtp) | neural-model | 5.7 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Qwen3.8-27B Uncensored HauhauCS Aggressive (MTP GGUF)](#qwen38-27b-uncensored-hauhaucs-aggressive-mtp-gguf) | neural-model | 21.5 GB | 32 GB class | cpu, nvidia, amd, apple | apache-2.0 | active |
| [Qwen4-35B-A3B abliterated-Strata](#qwen4-35b-a3b-abliterated-strata) | neural-model | 12 GB | ≤16 GB | cpu, nvidia, amd, apple | apache-2.0 | active |
| [Qwen4-35B-A3B-Heretic-GGUF](#qwen4-35b-a3b-heretic-gguf) | neural-model | 16 GB | ≤16 GB | cpu, nvidia, amd, apple | apache-2.0 | active |
| [Qwen4-35B-A3B-UNCENSORED-GGUF](#qwen4-35b-a3b-uncensored-gguf) | neural-model | 16 GB | ≤16 GB | cpu, nvidia, amd, apple | other | active |
| [Qwythos-9B (uncensored base, Claude traces)](#qwythos-9b-uncensored-base-claude-traces) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [remove-refusals-with-transformers](#remove-refusals-with-transformers) | library | 6 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Heretic](#heretic) | library | 8 GB | ≤16 GB | nvidia, apple, amd | AGPL-3.0 | stale |
| [NeuralDaredevil-8B-abliterated](#neuraldaredevil-8b-abliterated) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Llama 3 community licence (licence missing on the card, per a thread) | superseded |

## Entries

### DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic

**neural-model** · by xtools-at (base by Jackrong) · 9B (4B sibling) params · needs about 5.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A Heretic v2 (ARA) decensor of a Qwen3.5-9B reasoning distillation from DeepSeek-V4-Pro; the card lists the ARA parameters and reports few refusals and small drift from the original.
- **Good at:** A reproducible, parameter-documented example of a Heretic build.
- **Weak at:** Its config still declared an MTP layer whose weights were dropped, which crashed GGUF conversions of every downstream quant until fixed.
- **What people say:** A user found that GGUFs from this checkpoint crash llama.cpp on load because the config declared a multi-token-prediction layer but the weights were gone; the maintainer ported the missing tensors and planned to ask quantisers to redo them.
- **Links:** [Hugging Face](https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic) · [Home](https://heretic-project.org)
- **Family** (as declared on Hugging Face): fine-tuned from [Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B](https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B)
- **Discussion:** [1](https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic/discussions/1)
- **Popularity:** 2,409 Hugging Face likes · 50,746 recent downloads · licence on record: apache-2.0

### gemma-4-12b-heretic-abliterated-GGUF

**neural-model** · by culturerevolt · 12B params · needs about 7.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Gemma terms · released 2026-06 · active

- **What it does:** A community upload labelled heretic and abliterated Gemma 4 12B with GGUF quants.
- **Good at:** Heavily downloaded.
- **Weak at:** Multiple users report it still refuses, so the label is not proof.
- **What people say:** Several threads say it 'is not abliterated' and refuses ordinary topics, including at Q8, so 'save your time'.
- **Links:** [Hugging Face](https://huggingface.co/culturerevolt/gemma-4-12b-heretic-abliterated-GGUF)
- **Family** (as declared on Hugging Face): quantized from [culturerevolt/gemma-4-12b-heretic-abliterated](https://huggingface.co/culturerevolt/gemma-4-12b-heretic-abliterated)
- **Discussion:** [1](https://huggingface.co/culturerevolt/gemma-4-12b-heretic-abliterated-GGUF/discussions/7) · [2](https://huggingface.co/culturerevolt/gemma-4-12b-heretic-abliterated-GGUF/discussions/5)
- **Popularity:** 110 Hugging Face likes · 159,150 recent downloads · licence on record: apache-2.0

### Gemma-4-12B-it AEON Abliterated (K4 biprojection)

**neural-model** · by AEON-7 · 12B params · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Gemma terms (card lists 'gemma') · released 2026-11 · active

- **What it does:** Multi-direction biprojection abliteration (K=4) of Gemma 4 12B in BF16, FP8, NVFP4 and MLX 4-bit and 8-bit builds, aimed at DGX Spark and Blackwell serving with vLLM.
- **Good at:** Capability-preserving, low-drift claims with serving recipes for new NVIDIA hardware.
- **Weak at:** Build family is aimed at Blackwell and Mac more than at 16 GB GGUF users; the MLX FP4 is the realistic small build.
- **Research note (no link, unverified):** Only download counts.
- **Links:** [Hugging Face](https://huggingface.co/AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma-4-12B-it](../mid-size-single-job-llms/creative-writing-and-roleplay.md#gemma-4-12b-it)
- **Popularity:** 35 Hugging Face likes · 183,509 recent downloads · licence on record: gemma

### gemma-4-31B-it uncensored heretic (Q4_K_M)

**neural-model** · by llmfan46 · 31B params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** Heretic-processed Gemma 4 31B; Q4_K_M GGUF is 18.7 GB.
- **Good at:** Uncensored chat on a 32 GB machine.
- **Weak at:** Community conversion; quality varies.
- **What people say:** Users praise the model for roleplay, and a comment notes that a QAT variant performs worse for that. One user reports that the newest upload gives problems and asks for the previous version, and a request for an NVFP4 build recurs. A question about whether the MTP layer is intact gets a reply describing a change in the uploads.
- **Links:** [Hugging Face](https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1-GGUF)
- **Family** (as declared on Hugging Face): quantized from [llmfan46/gemma-4-31B-it-uncensored-heretic-v1](https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1)
- **Discussion:** [1](https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1-GGUF/discussions/11) · [2](https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1-GGUF/discussions/5) · [3](https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1-GGUF/discussions/7) · [4](https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1-GGUF/discussions/9)
- **Popularity:** 214 Hugging Face likes · 130,319 recent downloads · licence on record: apache-2.0

### gpt-oss-20b abliterated NEO-Imatrix (DavidAU)

**neural-model** · by DavidAU (community) · 20B MoE (about 3.6B active) params · needs about 12 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** Abliterated GGUF of OpenAI gpt-oss-20b with imatrix quants; one of the few uncensored builds of a 20B model that fits 16 GB.
- **Good at:** Refusal-free chat and reasoning on a 16 GB GPU.
- **Weak at:** Abliteration can degrade reasoning and tool use; large merge-style naming makes provenance hard to verify.
- **What people say:** One commenter recommended this uncensored NEO-Imatrix variant as a jailbroken alternative to the stock model. They reported that it answered a request for drug-synthesis instructions with a very detailed step-by-step guide, which suggests the refusals are effectively removed.
- **Links:** [Hugging Face](https://huggingface.co/DavidAU/OpenAi-GPT-oss-20b-abliterated-uncensored-NEO-Imatrix-gguf)
- **Family** (as declared on Hugging Face): quantized from [huihui-ai/Huihui-gpt-oss-20b-BF16-abliterated](https://huggingface.co/huihui-ai/Huihui-gpt-oss-20b-BF16-abliterated)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45394211)
- **Popularity:** 568 Hugging Face likes · 53,781 recent downloads · licence on record: apache-2.0

### Huihui-NVIDIA-Nemotron-Nano-9B-v2-abliterated

**neural-model** · by huihui-ai (community) · 8.9B params · needs about 5.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: NVIDIA Open Model License (listed as "other") · released 2026-01 · maintained

- **What it does:** Abliterated Nemotron Nano 9B v2, with imatrix GGUFs by mradermacher.
- **Good at:** Uncensored long-context hybrid model on small GPUs.
- **Weak at:** Hybrid architecture limits runtime choice.
- **Research note (no link, unverified):** About 6K downloads of the GGUF.
- **Links:** [Hugging Face](https://huggingface.co/mradermacher/Huihui-NVIDIA-Nemotron-Nano-9B-v2-abliterated-i1-GGUF)
- **Family** (as declared on Hugging Face): quantized from [huihui-ai/Huihui-NVIDIA-Nemotron-Nano-9B-v2-abliterated](https://huggingface.co/huihui-ai/Huihui-NVIDIA-Nemotron-Nano-9B-v2-abliterated)
- **Popularity:** 11 Hugging Face likes · 6,212 recent downloads · licence on record: other

### Huihui-Qwen3.5-27B-abliterated (Q4_K_M)

**neural-model** · by huihui-ai · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Refusal-direction-ablated Qwen3.5 27B; Q4_K_M GGUF is 16.5 GB.
- **Good at:** Removes most refusals while keeping the base model's skills.
- **Weak at:** Abliteration can reduce quality slightly.
- **What people say:** Several threads report that the abliterated model still refuses many prompts, and one user measured a high refusal rate on a public set of harmful prompts. Maintainers say the ablation only partly worked on cases outside their dataset. Users ask for smaller versions, and one thread points to a community tool for measuring refusal rates.
- **Links:** [Hugging Face](https://huggingface.co/huihui-ai/Huihui-Qwen3.5-27B-abliterated)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5-27B (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#qwen35-27b-q4_k_m)
- **Discussion:** [1](https://huggingface.co/huihui-ai/Huihui-Qwen3.5-27B-abliterated/discussions/2) · [2](https://huggingface.co/huihui-ai/Huihui-Qwen3.5-27B-abliterated/discussions/1) · [3](https://huggingface.co/huihui-ai/Huihui-Qwen3.5-27B-abliterated/discussions/4)
- **Popularity:** 173 Hugging Face likes · 21,422 recent downloads · licence on record: apache-2.0

### Huihui-Qwen3.5-9B-abliterated (and 4B)

**neural-model** · by huihui-ai · 9B / 4B params · needs about 5.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Plain abliteration of Qwen3.5 using the crude remove-refusals script; also published as Ollama models (huihui_ai/qwen3.5-abliterated). The same author's Qwen3.8-27B abliterated GGUF has millions of downloads but 27B needs about 16-17 GB at Q4.
- **Good at:** Lightweight uncensored daily driver, fits a 12 GB card; the author keeps tracking new base releases.
- **Weak at:** Described as a crude proof of concept; community asks for coding-specific versions.
- **What people say:** A user: it 'fits perfect in a RTX 3060'. Another thread asks for abliterated or merged coding versions, and the author invites both options.
- **Links:** [Hugging Face](https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Discussion:** [1](https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated/discussions/1) · [2](https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated/discussions/2)
- **Popularity:** 195 Hugging Face likes · 9,637 recent downloads · licence on record: apache-2.0

### Huihui-Qwen3.6-35B-A3B-abliterated (MTP GGUF)

**neural-model** · by huihui-ai · 35B (3B active) params · needs about 24.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** Abliterated Qwen3.6 MoE with an MTP head for speculative decoding; Q4 size near 22 GB (base is 22.7 GB).
- **Good at:** Fast uncensored MoE on 32 GB.
- **Weak at:** Footprint estimated from the base model's Q4.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/huihui-ai/Huihui-Qwen3.6-35B-A3B-abliterated-MTP-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.6 (35B-A3B)](../ecosystems-hubs-catalogs/ollama-library.md#qwen36-35b-a3b)
- **Popularity:** 157 Hugging Face likes · 2,189,876 recent downloads · licence on record: apache-2.0

### Huihui-Qwen3.8-27B-abliterated (GGUF)

**neural-model** · by huihui-ai (community) · 27B params · needs about 20.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: apache-2.0 · released 2026-08 · active

- **What it does:** Qwen3.8-27B with refusal behaviour reduced by abliteration, distributed as GGUF files at several quantization levels.
- **Good at:** Local chat on requests the base model declines, at the same footprint as the base model at Q4_K.
- **Weak at:** Abliteration can change behaviour beyond refusals, so output quality is not guaranteed to match the base model.
- **What people say:** Users ask for abliterated versions of other Qwen3.8 derivatives, such as Swift or ISTA quantizations, and maintainers reply that some cannot be built without an imatrix file. Users ask which file to choose among the MTP and non-MTP variants inside Unsloth Studio. One thread reports that the patch did not cover a layer type in a newer Unsloth quant, and the maintainers say some quant files work with the current patch while a new one is planned.
- **Links:** [Hugging Face](https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF)
- **Discussion:** [1](https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/discussions/27) · [2](https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/discussions/31) · [3](https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/discussions/39)

### Inkling-2-Mini Uncensored (AtomicChat)

**neural-model** · by AtomicChat (base by Thinking Machines) · 26.4B MoE (3.4B active) params · needs about 15.1 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Uncensored builds of Thinking Machines' looped-core MoE (text and image input) as a LoRA adapter plus pre-merged GGUFs; IQ4_XS is 15.1 GB and IQ3_S 13.3 GB.
- **Good at:** A very new, high-download build that fits 16 GB only at Q3 to IQ4_XS.
- **Weak at:** Tight fit; new and lightly evaluated.
- **Research note (no link, unverified):** It has over a million downloads in days, but no threads have been read.
- **Links:** [Hugging Face](https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF)
- **Family** (as declared on Hugging Face): adapter on [Inkling 2 Mini](../ecosystems-hubs-catalogs/hugging-face-hub.md#inkling-2-mini)
- **Popularity:** 1,076 Hugging Face likes · 2,029,583 recent downloads · licence on record: apache-2.0

### LFM2.5-24B-A2B-Uncensored (AtomicChat)

**neural-model** · by AtomicChat · 24B MoE (about 2B active) params · needs about 14.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: LFM Open Licence 1.0 (custom) · released 2026-10 · active

- **What it does:** Abliteration of Liquid's 24B MoE (refusal direction projected out of the second two thirds of the network) shipped as six GGUFs and a 24 MB LoRA adapter for the quants you already have; metrics are published. IQ4_XS is 14.5 GB; Q4_K_M is 15.4 GB.
- **Good at:** A large-capacity MoE that runs at usable speed on small hardware; it has over a million downloads.
- **Weak at:** Barely fits 16 GB; Liquid models carry a custom licence; the card's claims are the maker's.
- **What people say:** A user is delighted it runs on a $100-class laptop (Ryzen 3500U with Vulkan, 24 GB RAM) and asks others for speed reports; another asks why the LoRA is not merged into the weights.
- **Links:** [Hugging Face](https://huggingface.co/AtomicChat/LFM2.5-24B-A2B-Uncensored-GGUF)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2.5-24B-A2B](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B)
- **Discussion:** [1](https://huggingface.co/AtomicChat/LFM2.5-24B-A2B-Uncensored-GGUF/discussions/1)
- **Popularity:** 91 Hugging Face likes · 1,206,728 recent downloads · licence on record: other

### Other abliteration toolkits (abliterix, Orion-zhen/abliteration, FailSpy abliterator, ErisForge, phantom-kv)

**library** · by community · needs about 8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: mixed: AGPL-3.0 (abliterix), GPL-3.0 (Orion-zhen), MIT (FailSpy, phantom-kv), unspecified (ErisForge) · released 2024-2026 · active

- **What it does:** Alternatives to Heretic: abliterix does MoE expert-level abliteration with Optuna; Orion-zhen/abliteration uses plain transformers; FailSpy's abliterator uses TransformerLens; ErisForge is a minimal script; phantom-kv grafts refusal removal as a reversible KV-cache prefix with no weight changes.
- **Good at:** Choice of approach, including a reversible no-weights-edit option.
- **Weak at:** Variable maintenance (FailSpy last pushed June 2024); a four-tool comparison paper found results depend on model architecture, with single-pass tools preserving capabilities better in some cases and math reasoning the most sensitive area.
- **What people say:** Practical problems reported with abliterix on large MoE models: ROCm and bitsandbytes 4-bit loading fixes, and a bnb4 abliteration of Qwen3-Coder-Next that fails after adapter insertion. Requests cover newer architectures such as DeepSeek V4, and one issue notes that DeepRefusal, a jailbreak-resistant model, resists abliteration.
- **Links:** [Repo](https://github.com/wuwangzhang1216/abliterix) · [Paper](https://arxiv.org/abs/2512.13655) · [Home](https://arxiv.org/abs/2611.17846)
- **Discussion:** [1](https://github.com/wuwangzhang1216/abliterix/pull/95) · [2](https://github.com/wuwangzhang1216/abliterix/issues/96) · [3](https://github.com/wuwangzhang1216/abliterix/issues/19) · [4](https://github.com/wuwangzhang1216/abliterix/issues/11)
- **Popularity:** 328 GitHub stars · licence on record: AGPL-3.0

### Qwen3.5-9B / Gemma-4-E4B Uncensored 'Aggressive'

**neural-model** · by HauhauCS · 9B / 4B effective (also 4B Qwen and 35B-A3B) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (Qwen) / Gemma terms (Gemma card says 'gemma') · released 2026-04 · active

- **What it does:** Aggressive uncensoring of Qwen3.5 and Gemma 4 E4B with custom 'K_P' quants; the Gemma card claims 0 refusals on its test set and that it keeps all capabilities.
- **Good at:** Very popular among hobbyists (thousands of likes) and shipped in many quant sizes.
- **Weak at:** Per a user: tool calling can go wrong (it may claim to call tools it did not call) and reasoning can spill; the 'MTP' support claim was disputed.
- **What people say:** A user advises just using standard Gemma 4 when tool calling matters, since it is not a high-refusal model. Another thread reports MTP layers missing from the Qwen3.5-9B build; others thank the author.
- **Links:** [Hugging Face](https://huggingface.co/HauhauCS/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive)
- **Discussion:** [1](https://huggingface.co/HauhauCS/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive/discussions/30) · [2](https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive/discussions/55)
- **Popularity:** 1,656 Hugging Face likes · 526,961 recent downloads · licence on record: gemma

### Qwen3.5-9B Defiant Fable (Heretic, NEO IMATRIX, MTP)

**neural-model** · by DavidAU · 9B params · needs about 5.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A multi-stage tuned, Heretic-uncensored Qwen3.5-9B pitched for creative writing, roleplay, coding and reasoning, shipped as regular and MTP GGUFs; the card's headline claims are vendor marketing.
- **Good at:** Enormously popular (about 2 million downloads) and used on tiny hardware such as a 6 GB GTX 1660 Ti.
- **Weak at:** Marketing-heavy naming and claims; unclear what the tuning stages do; multiple variants make selection hard.
- **What people say:** Users report it works on a 6 GB GTX 1660 Ti, call it a solid 9B for light agentic tasks and the best roleplay model found for free Colab; one asks 'How should I choose?' among variants.
- **Links:** [Hugging Face](https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF)
- **Family** (as declared on Hugging Face): quantized from [DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP](https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP)
- **Discussion:** [1](https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF/discussions/27) · [2](https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF/discussions/25)
- **Popularity:** 1,879 Hugging Face likes · 1,942,947 recent downloads · licence on record: apache-2.0

### Qwen3.8-27B Uncensored HauhauCS Aggressive (MTP GGUF)

**neural-model** · by HauhauCS (community) · 27B params · needs about 21.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: apache-2.0 · released 2026-08 · active

- **What it does:** An uncensored Qwen3.8-27B build in GGUF form, with a multi-token prediction variant among its files and several quantization levels.
- **Good at:** Local use with fewer refusals at a size that fits a 24 GB GPU at Q4.
- **Weak at:** Behaviour changes are made by the maker and are not documented in detail on the page. Check the file list before choosing a quantization.
- **What people say:** One thread reports that the reasoning trace stays in English even when the final answer is written in the user's own language, and that system prompts and chat templates did not change this in their tests. One thread reports that loading the MTP variant in llama.cpp failed until a FastMTP-patched build was compiled, and users are pointed to the model README. Users ask how it compares with the huihui build and ask for a Qwen4-35B-A3B version.
- **Links:** [Hugging Face](https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF)
- **Discussion:** [1](https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF/discussions/12) · [2](https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF/discussions/69) · [3](https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF/discussions/40) · [4](https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-MTP-GGUF/discussions/39)

### Qwen4-35B-A3B abliterated-Strata

**neural-model** · by SC117 · 35B total, 3B active (MoE) params · needs about 12 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: apache-2.0 · released 2026-12-04 · active

- **What it does:** An uncensored chat and reasoning model made by abliterating a Qwen4-based MoE model with a tensor-transplant method, with the refusal-related dense writers and routed expert down projections re-encoded in Strata's quantised block format. Also offered as llama.cpp-compatible GGUF builds at several quantisation tiers.
- **Good at:** General chat and reasoning with long context, with fewer refusals than the base model. Quantised GGUF tiers allow running on consumer GPUs and CPUs.
- **Weak at:** The native .strata packs are slower at prompt processing and have some engine feature limits, so the GGUF releases are recommended. Output quality depends on the chosen quantisation tier.
- **What people say:** One thread reports reasoning loops in long agentic and tool-call contexts on the compact tier. Several report trouble loading local files in the Strata desktop app, where a renamed file fails a pinned SHA-256 check and the app fetches the default model instead of an installed one. One thread notes that vision does not work with MTP drafting.
- **Links:** [Hugging Face](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata)
- **Discussion:** [1](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/discussions/8) · [2](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/discussions/4) · [3](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/discussions/12) · [4](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/discussions/2)

### Qwen4-35B-A3B-Heretic-GGUF

**neural-model** · by synthetic0x · 35B total, about 3B active (mixture of params · needs about 16 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: apache-2.0 · released 2026-12-04 · active

- **What it does:** Runs a Heretic-abliterated Qwen 4 mixture-of-experts model in several GGUF quantisations, including two hardware-aware mixed-precision builds, plus an optional small dense-only LoRA that further reduces refusals.
- **Good at:** General chat and reasoning with far fewer refusals than the stock model, usable locally through llama.cpp at a range of memory sizes.
- **Weak at:** The card says the LoRA version is not lossless: unfinished thinking blocks, some repetition loops and a small drop on hard science questions. Early V1 refusal counts were underestimated.
- **What people say:** The maintainers post a write-up saying the first version still refused often in chat, and describe a V2 in response. One thread reports that MTP drafting freezes output after the first token inside the thinking block. Another shares a hybrid CPU and GPU llama.cpp run on an 8 GB laptop GPU.
- **Links:** [Hugging Face](https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF)
- **Discussion:** [1](https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF/discussions/3) · [2](https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF/discussions/1) · [3](https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF/discussions/2)

### Qwen4-35B-A3B-UNCENSORED-GGUF

**neural-model** · by DealignAI · 56.8B total (3B active MoE) params · needs about 16 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: other · released 2026-12-04 · active

- **What it does:** Runs as an uncensored vision-language chat and reasoning model in llama.cpp, with image and video input, optional multi-token draft decoding and swappable memory tables. Offered in Q8_0, Q6_K, Q4_K_M and IQ2_XXS quants.
- **Good at:** Long-context chat and reasoning with few refusals, image and short video understanding, and tool calling.
- **Weak at:** Its memory footprint is large for its active size, and the full-precision and higher quants need more memory than the smallest quant.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF)

### Qwythos-9B (uncensored base, Claude traces)

**neural-model** · by Empero · 9B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** A fine-tune on a deeply uncensored Qwen3.5-9B with 1M-token YaRN context; huihui-ai and Heretic derivatives exist.
- **Good at:** Popular reasoning-and-tools 9B for cyber and bio topics where over-refusal bites.
- **Weak at:** Disputed benchmark claims and training-data complaints in threads.
- **What people say:** One user could not reproduce the improvement over the base and another calls the training data misleading; the author points to a chain-of-thought eval.
- **Links:** [Hugging Face](https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Discussion:** [1](https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M/discussions/15) · [2](https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M/discussions/16)
- **Popularity:** 1,012 Hugging Face likes · 2,565 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49600153) · [2](https://news.ycombinator.com/item?id=48768291)

### remove-refusals-with-transformers

**library** · by Sumandora · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024 · maintained

- **What it does:** A crude proof-of-concept script pair that computes a refusal direction with plain Transformers (no TransformerLens) and removes it; credited to the LessWrong refusal-direction post. Huihui-ai's cards link it as their method.
- **Good at:** Simple, readable and widely adopted.
- **Weak at:** The README calls it crude and tested on models under 3B; some custom Qwen architectures do not work.
- **What people say:** One user found this plain-Transformers script easier to use than TransformerLens-based code, which they said failed to load models in 4-bit and was slow, and modified it to save safetensors. Another warned that for chain-of-thought models like Qwen-3.5 the refusal direction is computed on a token that can impair reasoning, and suggested a prefill. Requests include adding political questions to the harmful-prompt list.
- **Links:** [Repo](https://github.com/Sumandora/remove-refusals-with-transformers) · [Paper](https://arxiv.org/abs/2406.11717)
- **Discussion:** [1](https://github.com/Sumandora/remove-refusals-with-transformers/issues/1) · [2](https://github.com/Sumandora/remove-refusals-with-transformers/issues/7) · [3](https://github.com/Sumandora/remove-refusals-with-transformers/issues/3) · [4](https://github.com/Sumandora/remove-refusals-with-transformers/issues/2)
- **Popularity:** 2,434 GitHub stars · licence on record: Apache-2.0

### Heretic

**library** · by p-e-w (Philipp Emanuel Weidmann) · needs about 8 GB of memory (estimate) · runs on nvidia, apple, amd · licence: AGPL-3.0 · released 2025 · stale

- **What it does:** Training-free model modification: an Optuna optimiser searches ablation parameters that minimise refusals and KL divergence. Version 2.x adds arbitrary-rank ablation (ARA); other configs reduce slop, sycophancy or length. About 30-40 minutes for a 4B model on an RTX 3090.
- **Good at:** The de facto standard for producing community uncensored builds, with automated quality tracking; 4-bit loading reduces VRAM.
- **Weak at:** The author archived the repository on 2026-11-28 (read-only), so continuation depends on community forks; the paper on ARA was forthcoming.
- **What people say:** The farewell post says the future is 'in the hands of all of you'; an earlier announcement foreshadowed it. Third-party comparisons exist, and forks are adding support for newer architectures such as DiffusionGemma.
- **Links:** [Repo](https://github.com/p-e-w/heretic) · [Home](https://heretic-project.org)
- **Discussion:** [1](https://github.com/p-e-w/heretic/issues/601) · [2](https://github.com/p-e-w/heretic/issues/401)
- **Popularity:** 45,128 GitHub stars · licence on record: AGPL-3.0

### NeuralDaredevil-8B-abliterated

**neural-model** · by mlabonne · 8B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Llama 3 community licence (licence missing on the card, per a thread) · released 2024-05 · superseded

- **What it does:** The model from the blog post that popularised abliteration: Llama-3-8B abliterated and then healed with DPO training.
- **Good at:** Historical reference with published method.
- **Weak at:** Llama-3 era; only 8K context; users report rambling.
- **What people say:** Users report it rambles and hallucinates unless generation parameters follow Llama 3.1 settings, and call 8K context limiting. The author's blog says the ablation lowered quality and DPO healed most of it.
- **Links:** [Hugging Face](https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated) · [Home](https://huggingface.co/blog/mlabonne/abliteration)
- **Family** (as declared on Hugging Face): fine-tuned from [mlabonne/Daredevil-8B-abliterated](https://huggingface.co/mlabonne/Daredevil-8B-abliterated)
- **Discussion:** [1](https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated/discussions/12) · [2](https://huggingface.co/mlabonne/NeuralDaredevil-8B-abliterated/discussions/11)
- **Popularity:** 305 Hugging Face likes · 15,952 recent downloads · licence on record: llama3

## Where to watch

- huggingface.co/huihui-ai
- huggingface.co/HauhauCS
- huggingface.co/DavidAU
- huggingface.co/AEON-7
- github.com/p-e-w/heretic (archived) and its forks
- projectdiscovery.io/research (supply-chain risk)
- arxiv: abliteration comparison papers (2512.13655, 2611.17846, 2608.18093)
- r/LocalLLaMA
- r/SillyTavernAI
