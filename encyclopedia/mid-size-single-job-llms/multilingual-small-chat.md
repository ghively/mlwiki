# Multilingual small chat

*Family: [Mid-size single-job LLMs](README.md) · 22 entries · maturity: moving-fast · researched 2026-12-02*

Small chat models trained or tuned to work well in many languages, including low-resource ones, with a footprint of a few GB.

**Uses:** Non-English assistants and translation; Local chatbots for specific regions; Multilingual document summarisation; On-device assistants in local languages

## State of play

Gemma 4 (140+ languages, Apache-2.0, official QAT GGUFs) and Qwen3.5/3.8 (201 languages) set the general baseline; specialists sit on top for a region. Cohere's Tiny Aya (3.35B, around 70 languages, regional Earth, Fire and Water variants) is the language-coverage specialist but is non-commercial. Europe has fully open projects: EuroLLM (9B and 22B refreshed in 2026), Swiss Apertus (claims 1,000+ languages and fully open data), and Spain's Salamandra, all Apache-2.0. Asia has Swallow (Japanese), Kanana (Korean), EXAONE (Korean, non-commercial), SEA-LION (Southeast Asia) and Sarvam (Indic). Practitioners warn that languages outside the training list break down (Liquid's LFM models in Russian) and that most models still lack tool calling in their non-English training.

## What's still missing

Low-resource languages still rely on non-commercial Tiny Aya or large models; there is no Apache-2.0 3B that covers 70+ languages well, and tool calling in non-English remains unreliable. Open Hindi, Arabic and African-language chat models at 9B or below with permissive licences are thin.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apertus-8B-Instruct-2509 (and v1.5)](#apertus-8b-instruct-2509-and-v15) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (gated, with an acceptable-use policy) | active |
| [EuroLLM-9B-Instruct-2512 and 22B](#eurollm-9b-instruct-2512-and-22b) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [EXAONE 4.0.1 32B (Q4_K_M)](#exaone-401-32b-q4_k_m) | neural-model | 21 GB | 32 GB class | nvidia, apple, amd, cpu | EXAONE licence (non-commercial) | maintained |
| [EXAONE-3.5 (2.4B, 7.8B)](#exaone-35-24b-78b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple, amd | EXAONE licence (research, non-commercial) | maintained |
| [Falcon-H1-Tiny-Multilingual-100M-Instruct](#falcon-h1-tiny-multilingual-100m-instruct) | neural-model | 0.25 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser, mcu | Falcon LLM licence (listed as "other") | active |
| [Gemma 4 (E2B, E4B, 12B)](#gemma-4-e2b-e4b-12b) | neural-model | 5.2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | active |
| [Gemma 4 31B-it (Q4_K_M)](#gemma-4-31b-it-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Gemma-SEA-LION-v3-9B-IT](#gemma-sea-lion-v3-9b-it) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, apple, amd | card lists MIT (check Gemma terms of the base) | maintained |
| [Inkling-2-Mini GSQ-RCO GGUF](#inkling-2-mini-gsq-rco-gguf) | neural-model | 8.98 GB | ≤16 GB |  | Apache-2.0 | active |
| [Kanana-2-3B-instruct (and 1.3B)](#kanana-2-3b-instruct-and-13b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple, amd, phone | Kanana open licence (custom) | active |
| [LFM2.5-8B-A1B](#lfm25-8b-a1b) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, apple, amd, phone | LFM Open Licence 1.0 (custom) | active |
| [Ministral 3 (3B, 8B, 14B)](#ministral-3-3b-8b-14b) | neural-model | 5.2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [NVIDIA-Nemotron-Nano-9B-v2-Japanese](#nvidia-nemotron-nano-9b-v2-japanese) | neural-model | 5.8 GB | ≤16 GB | cpu, nvidia, amd, apple | NVIDIA Open Model License (listed as "other") | active |
| [Qwen3-Swallow-8B-RL (v0.2)](#qwen3-swallow-8b-rl-v02) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [Qwen3.5 small series (0.8B, 2B, 4B, 9B)](#qwen35-small-series-08b-2b-4b-9b) | neural-model | 5.7 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | active |
| [Salamandra-7B-instruct (and 2B)](#salamandra-7b-instruct-and-2b) | neural-model | 4.7 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | maintained |
| [Sarvam-1](#sarvam-1) | neural-model | 1.6 GB | ≤16 GB | cpu, nvidia, apple, phone, amd | not shown on the card | maintained |
| [Tiny Aya (global, earth, fire, water)](#tiny-aya-global-earth-fire-water) | neural-model | 2.2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | CC-BY-NC-4.0 (non-commercial, gated) | active |
| [TranslateGemma (4B, 12B)](#translategemma-4b-12b) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, amd, phone | gated (manual approval); Gemma terms | active |
| [TranslateGemma 27B-it (Q4_K_M)](#translategemma-27b-it-q4_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Gemma terms | active |
| [Aya Expanse 32B (Q4_K_M)](#aya-expanse-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | CC-BY-NC-4.0 | stale |
| [Aya Expanse 8B](#aya-expanse-8b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple, amd | CC-BY-NC-4.0 (non-commercial, gated) | superseded |

## Entries

### Apertus-8B-Instruct-2509 (and v1.5)

**neural-model** · by Swiss National AI Institute (ETH Zurich and EPFL) · 8B (also 70B and 1.5B) params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (gated, with an acceptable-use policy) · released 2025-09 · active

- **What it does:** Fully open model (weights, data and recipe) pretrained on 15T tokens with a staged curriculum and a 'Goldfish' memorisation objective; the card claims 1,811 native languages and an output filter for deletion requests. Apertus v1.5 (2026-11) adds image and audio reasoning.
- **Good at:** Transparent training data and licensing, and wide language reach.
- **Weak at:** Gated download; tooling needed newer vLLM and templates; wide language claims are about coverage, not parity.
- **What people say:** Builders post a private offline home assistant built on it ('Jessie'), a vLLM configuration guide for an RTX 3090 and a root-cause note on a vLLM segfault.
- **Links:** [Hugging Face](https://huggingface.co/swiss-ai/Apertus-8B-Instruct-2509) · [Paper](https://arxiv.org/abs/2509.14233)
- **Family** (as declared on Hugging Face): fine-tuned from [swiss-ai/Apertus-8B-2509](https://huggingface.co/swiss-ai/Apertus-8B-2509)
- **Discussion:** [1](https://huggingface.co/swiss-ai/Apertus-8B-Instruct-2509/discussions/30) · [2](https://huggingface.co/swiss-ai/Apertus-8B-Instruct-2509/discussions/29)
- **Popularity:** 497 Hugging Face likes · 15,685 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45144461)

### EuroLLM-9B-Instruct-2512 and 22B

**neural-model** · by UTTER project (Instituto Superior Tecnico, Unbabel, Edinburgh and others, EU funded) · 9B / 22B params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** Open models for all 24 official EU languages plus Arabic, Chinese, Russian, Japanese, Korean, Hindi, Turkish and others (35 total); the 2512 refresh adds long-context extension and a new post-training recipe. The 22B needs about 13 GB at Q4 (estimate).
- **Good at:** European language coverage under Apache-2.0 from a public research consortium.
- **Weak at:** Fewer fine-tunes than Gemma or Qwen; community feedback ranks it below Salamandra in at least one language.
- **What people say:** A Croatian-language user finds Salamandra translates better than EuroLLM. A thread on the 2512 card just asks if more models will follow.
- **Links:** [Hugging Face](https://huggingface.co/utter-project/EuroLLM-9B-Instruct-2512) · [Home](https://huggingface.co/utter-project/EuroLLM-22B-2512)
- **Family** (as declared on Hugging Face): fine-tuned from [utter-project/EuroLLM-9B-2512](https://huggingface.co/utter-project/EuroLLM-9B-2512)
- **Discussion:** [1](https://huggingface.co/BSC-LT/salamandra-7b-instruct/discussions/11) · [2](https://huggingface.co/utter-project/EuroLLM-9B-Instruct-2512/discussions/1)
- **Popularity:** 18 Hugging Face likes · 9,612 recent downloads · licence on record: apache-2.0

### EXAONE 4.0.1 32B (Q4_K_M)

**neural-model** · by LG AI Research · 32B params · needs about 21 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: EXAONE licence (non-commercial) · released 2025-08 · maintained

- **What it does:** Korean, English and Spanish 32B reasoning/chat; Q4_K_M GGUF is 19.3 GB.
- **Good at:** Korean language work with a hybrid reasoning mode.
- **Weak at:** Restrictive licence.
- **What people say:** One thread reports that on long outputs the model sometimes collapses into repeating a single token. Maintainers ask for the input and output needed to reproduce it.
- **Links:** [Hugging Face](https://huggingface.co/LGAI-EXAONE/EXAONE-4.0.1-32B)
- **Family** (as declared on Hugging Face): fine-tuned from [EXAONE 4.0 32B](../general-purpose-local-llms/general-purpose-32-gb-class-llms-20-36b-quantized-to-fit-24-28-gb.md#exaone-40-32b)
- **Discussion:** [1](https://huggingface.co/LGAI-EXAONE/EXAONE-4.0.1-32B/discussions/1)
- **Popularity:** 28 Hugging Face likes · 8,266 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “The EXAONE 4.0 models can be used as agents with their tool calling capabilities.” [source](https://huggingface.co/LGAI-EXAONE/EXAONE-4.0.1-32B)

### EXAONE-3.5 (2.4B, 7.8B)

**neural-model** · by LG AI Research · 2.4B / 7.8B (32B also) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: EXAONE licence (research, non-commercial) · released 2024-12 · maintained

- **What it does:** Bilingual English and Korean instruct models with 32K context; AWQ builds from LG.
- **Good at:** Korean at small sizes.
- **Weak at:** Custom restrictive licence; only two languages.
- **What people say:** One user says EXAONE-3.5-7.8B-Instruct was excellent at turning podcast transcripts into show notes and summaries. Another lists the 2.4B instruct model among small models that handle text processing and storytelling well.
- **Links:** [Hugging Face](https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43340989) · [2](https://news.ycombinator.com/item?id=43341712)
- **Popularity:** 163 Hugging Face likes · 458,576 recent downloads · licence on record: other

### Falcon-H1-Tiny-Multilingual-100M-Instruct

**neural-model** · by TII · 108M params · needs about 0.25 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser, mcu · licence: Falcon LLM licence (listed as "other") · released 2026-01 · active

- **What it does:** About 100M-parameter hybrid Falcon-H1 instruct model aimed at edge devices, multilingual.
- **Good at:** Smallest multilingual chat model with a vendor release; simple instruction following on a phone or Pi.
- **Weak at:** Too small for reasoning or reliable facts.
- **Research note (no link, unverified):** About 14 likes and 10K downloads; treated as an edge-demo model.
- **Links:** [Hugging Face](https://huggingface.co/tiiuae/Falcon-H1-Tiny-Multilingual-100M-Instruct)
- **Popularity:** 14 Hugging Face likes · 2,321 recent downloads · licence on record: other

### Gemma 4 (E2B, E4B, 12B)

**neural-model** · by Google DeepMind · 2B to 12B effective (also 26B-A4B and 31B) params · needs about 5.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2026 · active

- **What it does:** Multimodal family with multilingual support in over 140 languages, 128K context in the small models and 256K in the medium ones, configurable thinking, native system prompt and function calling. Official QAT q4_0 GGUFs are 5.2 GB (E4B) and 7.0 GB (12B).
- **Good at:** The default multilingual small model for most people; huge fine-tune and quantisation ecosystem.
- **Weak at:** Smaller E2B and E4B lag far behind in low-resource languages compared with specialists; tool-call templates have had bugs in community GGUFs.
- **What people say:** Its huge variant ecosystem (uncensored, roleplay, finance, Turkish legal and more) shows people build on it first. Template fixes and chat-template pull requests fill its Hub page.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E4B-it) · [Home](https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-E4B](https://huggingface.co/google/gemma-4-E4B); others here built on it: [OpenVINO model hub on Hugging Face (LLMs, Whisper, Kokoro, rerankers as -ov repos)](../ecosystems-hubs-catalogs/intel-geti-and-openvino-open-model-zoo.md#openvino-model-hub-on-hugging-face-llms-whisper-kokoro-rerankers-as--ov-repos), [Gemma-4-E4B Godot (bekoozkan)](../mid-size-single-job-llms/engine-verified-language-coders.md#gemma-4-e4b-godot-bekoozkan), [HeliosLM HDL E4B](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#helioslm-hdl-e4b)
- **Discussion:** [1](https://huggingface.co/HauhauCS/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive/discussions/30)
- **Popularity:** 1,984 Hugging Face likes · 3,782,915 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Featuring both Dense and Mixture-of-Experts (MoE) architectures, Gemma 4 is well-suited for tasks like text generation, coding, and reasoning.” “They are well-suited for reasoning, agentic workflows, coding, and multimodal understanding.” “Coding – Code generation, completion, and correction.” [source](https://huggingface.co/google/gemma-4-E4B-it)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50690695) · [2](https://news.ycombinator.com/item?id=50699746)

### Gemma 4 31B-it (Q4_K_M)

**neural-model** · by Google · 31B params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Multilingual dense Gemma 4; Q4_K_M GGUF is 18.3 GB.
- **Good at:** Broad language coverage.
- **Weak at:** Slower than the 26B-A4B MoE.
- **What people say:** Commenters use Gemma 4 31B for chat and coding. One uses the QAT variant daily with opencode and reports much better speed after llama.cpp added MTP support. Other reports are less positive: one finds it slow on an M1 Max laptop, one suspects a chat-template problem, and one says it missed distant objects at lower image resolution, which raised the cost of a camera task.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-31B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-31B](https://huggingface.co/google/gemma-4-31B); others here built on it: [Gemma 4 31B-it (Q4_K_M)](../agents-safety/tool-function-calling-small-llms.md#gemma-4-31b-it-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48560960) · [2](https://news.ycombinator.com/item?id=49100850) · [3](https://news.ycombinator.com/item?id=48727874) · [4](https://news.ycombinator.com/item?id=49527182)
- **Popularity:** 4,430 Hugging Face likes · 5,096,160 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48886223)

### Gemma-SEA-LION-v3-9B-IT

**neural-model** · by AI Singapore · 9B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: card lists MIT (check Gemma terms of the base) · released 2025-04 · maintained

- **What it does:** Gemma-2-9B tuned for Southeast Asian languages (Burmese, Filipino, Indonesian, Javanese, Khmer, Lao, Malay, Sundanese, Tamil, Thai, Vietnamese and others). The same group now ships SEA-LION v4 on Gemma 4 and Qwen bases.
- **Good at:** Southeast Asian language coverage not found in general models.
- **Weak at:** Older Gemma 2 base; newer v4 builds are 27B to 30B and too big.
- **What people say:** One thread reports that the README asked users to edit softcapping keys in config.json before running the model; the maintainers replied that the section is outdated and the patch is not needed with current vLLM.
- **Links:** [Hugging Face](https://huggingface.co/aisingapore/Gemma-SEA-LION-v3-9B-IT)
- **Family** (as declared on Hugging Face): fine-tuned from [aisingapore/Gemma-SEA-LION-v3-9B](https://huggingface.co/aisingapore/Gemma-SEA-LION-v3-9B); superseded by [aisingapore/Qwen-SEA-LION-v4.5-27B-IT](https://huggingface.co/aisingapore/Qwen-SEA-LION-v4.5-27B-IT)
- **Discussion:** [1](https://huggingface.co/aisingapore/Gemma-SEA-LION-v3-9B-IT/discussions/2)
- **Popularity:** 13 Hugging Face likes · 3,339 recent downloads · licence on record: mit

### Inkling-2-Mini GSQ-RCO GGUF

**neural-model** · by ISTA-DASLab (IST Austria) · 26.4B total (looped sparse MoE, 128 experts, 8 active per token) params · needs about 8.98 GB of memory (estimate) · licence: Apache-2.0 · released 2026-11-26 · active

- **What it does:** Provides non-uniform GGUF quantizations of Inkling-2-Mini at four sizes (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S), with each tensor assigned its own quantization type by a gradient-based search under a size budget. Includes a vision projector and a draft model for speculative decoding.
- **Good at:** Keeping quality close to the base model at low bit-widths; the IQ3_S build is described as closest to the base model.
- **Weak at:** Needs about 9 to 11 GB for the builds listed, and the card gives no notes on languages or other limits beyond the benchmarks it omits.
- **What people say:** Users ask for multi-token prediction draft support, and one reply reports faster decoding when pairing a draft model with the IQ3_S quant. Some report endless reasoning loops at IQ3_S, and others ask for larger quants, which the maintainers say falls outside the release's aim of running on small hardware.
- **Links:** [Hugging Face](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Inkling 2 Mini](../ecosystems-hubs-catalogs/hugging-face-hub.md#inkling-2-mini)
- **Discussion:** [1](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF/discussions/2) · [2](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF/discussions/9) · [3](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF/discussions/6) · [4](https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF/discussions/15)
- **Popularity:** 470 Hugging Face likes · 261,617 recent downloads · licence on record: apache-2.0

### Kanana-2-3B-instruct (and 1.3B)

**neural-model** · by Kakao · 3B / 1.3B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd, phone · licence: Kanana open licence (custom) · released 2026-07 · active

- **What it does:** Kakao's second-generation Korean-first small language models.
- **Good at:** Korean on-device chat.
- **Weak at:** Custom licence; limited coverage beyond Korean and English.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/kakaocorp/kanana-2-3b-instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [kakaocorp/kanana-2-3b-base](https://huggingface.co/kakaocorp/kanana-2-3b-base)
- **Popularity:** 16 Hugging Face likes · 5,369 recent downloads · licence on record: other

### LFM2.5-8B-A1B

**neural-model** · by Liquid AI · 8B MoE (about 1B active) params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd, phone · licence: LFM Open Licence 1.0 (custom) · released 2026-08 · active

- **What it does:** Hybrid edge model with eight listed languages (English, Arabic, Chinese, French, German, Japanese, Korean, Spanish) designed for phones and laptops; the 24B-A2B sibling is a larger MoE.
- **Good at:** Speed on CPU and low memory.
- **Weak at:** Languages outside the eight break down (Russian hallucinates); tool calling is fragile at Q4.
- **What people say:** A user reports Russian answers are wrong because the language is not supported. Another says Q4 fails as an agent but Q5 works much better.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [LFM2.5-8B-A1B](../mid-size-single-job-llms/small-coding-agents.md#lfm25-8b-a1b)
- **Discussion:** [1](https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF/discussions/5) · [2](https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF/discussions/8)
- **Popularity:** 338 Hugging Face likes · 148,832 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49258097) · [2](https://news.ycombinator.com/item?id=48337105)

### Ministral 3 (3B, 8B, 14B)

**neural-model** · by Mistral AI · 3B / 8B / 14B (with reasoning 14B) params · needs about 5.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** Edge models with vision, native function calling and JSON output, 256K context and support for English, French, Spanish, German, Italian, Portuguese, Dutch, Chinese, Japanese, Korean and Arabic; the 8B Q4_K_M GGUF is 5.2 GB.
- **Good at:** Strong European languages, tools and long documents in a small file.
- **Weak at:** Language list is a dozen, not hundreds; vLLM needed a recent version (a KeyError report).
- **What people say:** A user finds it 'much better than llama3.3 8b' at summarising 16k-token contexts. Others report a vLLM 'ministral3' KeyError until updating.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512) · [Paper](https://arxiv.org/abs/2601.08584)
- **Family** (as declared on Hugging Face): quantized from [mistralai/Ministral-3-8B-Base-2512](https://huggingface.co/mistralai/Ministral-3-8B-Base-2512)
- **Discussion:** [1](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512/discussions/5) · [2](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512/discussions/1)
- **Popularity:** 228 Hugging Face likes · 66,641 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49607711) · [2](https://news.ycombinator.com/item?id=48853510)

### NVIDIA-Nemotron-Nano-9B-v2-Japanese

**neural-model** · by NVIDIA · 8.9B params · needs about 5.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: NVIDIA Open Model License (listed as "other") · released 2026-02 · active

- **What it does:** Japanese-adapted version of Nemotron Nano 9B v2 trained with Japanese persona, agentic and instruction data.
- **Good at:** Japanese chat and tool-use with the hybrid model's long-context efficiency.
- **Weak at:** Hybrid architecture needs runtime support; NVIDIA licence.
- **Research note (no link, unverified):** Over 1M Hub downloads and 142 likes, so far more used than most national-language fine-tunes.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2-Japanese)
- **Family** (as declared on Hugging Face): fine-tuned from [NVIDIA Nemotron Nano 9B v2](../mid-size-single-job-llms/small-math-reasoners.md#nvidia-nemotron-nano-9b-v2)
- **Popularity:** 142 Hugging Face likes · 3,062 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “NVIDIA-Nemotron-Nano-9B-v2-Japanese is a large language model (LLM) trained from scratch by NVIDIA and designed as a unified model for both reasoning and non-reasoning tasks, specifically optimized for the Japanese language.” [source](https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2-Japanese)

### Qwen3-Swallow-8B-RL (v0.2)

**neural-model** · by Institute of Science Tokyo (Swallow) · 8B (30B-A3B and 32B also) params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Bilingual Japanese and English models made by continued pretraining, SFT and RL with verifiable rewards on Qwen3, improving Japanese and Japanese-English translation while keeping math and code skills.
- **Good at:** Japanese chat and translation at 8B under Apache-2.0.
- **Weak at:** Only two languages; reasoning outputs are long.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/tokyotech-llm/Qwen3-Swallow-8B-RL-v0.2)
- **Family** (as declared on Hugging Face): fine-tuned from [tokyotech-llm/Qwen3-Swallow-8B-SFT-v0.2](https://huggingface.co/tokyotech-llm/Qwen3-Swallow-8B-SFT-v0.2)
- **Popularity:** 14 Hugging Face likes · 3,389 recent downloads · licence on record: apache-2.0

### Qwen3.5 small series (0.8B, 2B, 4B, 9B)

**neural-model** · by Alibaba Qwen · 0.8B to 9B params · needs about 5.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Natively multimodal hybrid models with expanded support for 201 languages and dialects; 9B Q4_K_M is about 5.7 GB.
- **Good at:** Broadest language coverage at tiny sizes, with Chinese and many Asian languages strongest.
- **Weak at:** Thinking mode burns tokens; some Hub reports of loading problems in older runtimes for community GGUFs.
- **What people say:** Users of a Qwen3.5-9B-based uncensored build report it fits an RTX 3060 and is a 'perfect size'; many builds show it is the 2026 hobbyist default.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-9B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-9B-Base](https://huggingface.co/Qwen/Qwen3.5-9B-Base); others here built on it: [scadcoder-qwen3.5-9b](../long-tail-domains/text-to-cad.md#scadcoder-qwen35-9b), [Estragon-9B](../mid-size-single-job-llms/engine-verified-language-coders.md#estragon-9b), [CaptchaKraken v1.2](../security-ops/captcha-and-visual-challenge-solving-threat-model-beside-bot-defence.md#captchakraken-v12), [Clairic-flash](../documents-text/receipt-and-invoice-extraction-to-json.md#clairic-flash), [Cloudflare Clef Flash (9B)](../agents-safety/decision-pick-one-of-n-encoders.md#cloudflare-clef-flash-9b), [Lumine 2](../robotics-games-simulation/game-playing-and-npc-agents.md#lumine-2) and 10 more
- **Discussion:** [1](https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated/discussions/1)
- **Popularity:** 2,390 Hugging Face likes · 5,354,462 recent downloads · licence on record: apache-2.0

### Salamandra-7B-instruct (and 2B)

**neural-model** · by Barcelona Supercomputing Center (BSC-LT) · 7B (2B and 40B also) params · needs about 4.7 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** Pre-trained from scratch on 35 European languages plus code, with all training scripts public; a Spanish legal sibling is built on it. The card warns the instruct model is a first proof of concept not aligned with RLHF.
- **Good at:** Catalan, Spanish, Basque, Galician and other EU languages under Apache-2.0.
- **Weak at:** Not aligned beyond instruction tuning; one user could not get acceptable results from quantisations.
- **What people say:** A user is 'amazed' at its Croatian translations, better than EuroLLM and than other smaller models that fit in 24 GB. Another says quantised versions gave poor results.
- **Links:** [Hugging Face](https://huggingface.co/BSC-LT/salamandra-7b-instruct) · [Paper](https://huggingface.co/papers/2502.08489)
- **Family** (as declared on Hugging Face): fine-tuned from [BSC-LT/salamandra-7b](https://huggingface.co/BSC-LT/salamandra-7b)
- **Discussion:** [1](https://huggingface.co/BSC-LT/salamandra-7b-instruct/discussions/11) · [2](https://huggingface.co/BSC-LT/salamandra-7b-instruct/discussions/8)
- **Popularity:** 85 Hugging Face likes · 24,971 recent downloads · licence on record: apache-2.0

### Sarvam-1

**neural-model** · by Sarvam AI · 2B params · needs about 1.6 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, amd · licence: not shown on the card · released 2024-11 · maintained

- **What it does:** A 2B text-completion model optimised for ten Indian languages with a token-efficient tokenizer; it is a base model to fine-tune, not a chat model.
- **Good at:** Indic language token efficiency and a tiny footprint.
- **Weak at:** Not instruction-tuned; larger Sarvam models (30B, 105B) are too big.
- **What people say:** One thread asks which chat template to use when fine-tuning this base model for instruction following and multi-turn chat; a reply supplies a template.
- **Links:** [Hugging Face](https://huggingface.co/sarvamai/sarvam-1)
- **Discussion:** [1](https://huggingface.co/sarvamai/sarvam-1/discussions/1)
- **Popularity:** 157 Hugging Face likes · 4,726 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “Sarvam-1 is a 2-billion parameter language model specifically optimized for Indian languages.” [source](https://huggingface.co/sarvamai/sarvam-1)

### Tiny Aya (global, earth, fire, water)

**neural-model** · by Cohere Labs · 3.35B params · needs about 2.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: CC-BY-NC-4.0 (non-commercial, gated) · released 2026-02 · active

- **What it does:** Compact multilingual chat model covering around 70 languages (including African, South and Southeast Asian ones) with region-aware post-training; the global model has a 2.1 GB Q4_K_M GGUF.
- **Good at:** Language coverage and balance at under 3 GB.
- **Weak at:** Non-commercial licence; no tool calling out of the box (Cohere says it needs fine-tuning); LoRA fine-tunes can stop incorrectly unless both end tokens are set.
- **What people say:** Hub threads: tool calling works only occasionally and needs finetuning, and a stop-token confusion turned out to come from a LoRA fine-tune, fixed with eos ids 3 and 6.
- **Links:** [Hugging Face](https://huggingface.co/CohereLabs/tiny-aya-global) · [Paper](https://arxiv.org/abs/2603.11510) · [Home](https://huggingface.co/CohereLabs/tiny-aya-global-GGUF)
- **Family** (as declared on Hugging Face): fine-tuned from [CohereLabs/tiny-aya-base](https://huggingface.co/CohereLabs/tiny-aya-base); others here built on it: [SushiOrbit tinyaya-global-medical](../mid-size-single-job-llms/medical-llms.md#sushiorbit-tinyaya-global-medical)
- **Discussion:** [1](https://huggingface.co/CohereLabs/tiny-aya-global/discussions/7) · [2](https://huggingface.co/CohereLabs/tiny-aya-global/discussions/15)
- **Popularity:** 213 Hugging Face likes · 30,896 recent downloads · licence on record: cc-by-nc-4.0

### TranslateGemma (4B, 12B)

**neural-model** · by Google · 4B / 12B (27B also) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, amd, phone · licence: gated (manual approval); Gemma terms · released 2026-01 · active

- **What it does:** Gemma-based models specialised for translation, not general chat, with image-text input support.
- **Good at:** Translation quality per size, one job well.
- **Weak at:** Gated manual access; not a general assistant.
- **What people say:** Users find TranslateGemma gives great results for its size, for example in an Android Studio localization plugin, and one calls it simply great. It is also used as a local model for rephrasing text and in a live-translation site where it was one of the few models tried.
- **Links:** [Hugging Face](https://huggingface.co/google/translategemma-4b-it)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49311345) · [2](https://news.ycombinator.com/item?id=47585755) · [3](https://news.ycombinator.com/item?id=47851124) · [4](https://news.ycombinator.com/item?id=47431107)
- **Popularity:** 932 Hugging Face likes · 10,293 recent downloads · licence on record: gemma
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47847238)

### TranslateGemma 27B-it (Q4_K_M)

**neural-model** · by Google · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Gemma terms · released 2026-01 · active

- **What it does:** Translation-specialised 27B Gemma; Q4_K_M GGUF is 16.5 GB.
- **Good at:** Translation across many languages.
- **Weak at:** Translation only; not a general assistant.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/google/translategemma-27b-it)
- **Family** (as declared on Hugging Face): others here built on it: [TranslateGemma 27B-it (Q4_K_M)](../long-tail-domains/subtitle-translation-and-matching.md#translategemma-27b-it-q4_k_m)
- **Popularity:** 415 Hugging Face likes · 4,724 recent downloads · licence on record: gemma

### Aya Expanse 32B (Q4_K_M)

**neural-model** · by Cohere Labs · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: CC-BY-NC-4.0 · released 2024-10 · stale

- **What it does:** Multilingual 32B covering 23 languages; Q4_K_M GGUF is 19.8 GB.
- **Good at:** Balanced multilingual chat.
- **Weak at:** Non-commercial licence; older.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/CohereLabs/aya-expanse-32b)
- **Family** (as declared on Hugging Face): others here built on it: [Aya Expanse 32B (Q4_K_M)](../documents-text/machine-translation.md#aya-expanse-32b-q4_k_m)
- **Popularity:** 303 Hugging Face likes · 4,754 recent downloads · licence on record: cc-by-nc-4.0

### Aya Expanse 8B

**neural-model** · by Cohere Labs · 8B (32B also) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: CC-BY-NC-4.0 (non-commercial, gated) · released 2024-10 · superseded

- **What it does:** Cohere's earlier 23-language chat model; the 8B has an 8K context window.
- **Good at:** Good German and Chinese prose at 8B in users' words.
- **Weak at:** 8K context, non-commercial licence, GPT-style tics and character confusion in roleplay; superseded by Tiny Aya for small sizes.
- **What people say:** One German user is impressed by its German but dislikes the 8,000-token limit; a Chinese-language review calls the 8B 'a bit dumb' compared with the 32B, which it praises.
- **Links:** [Hugging Face](https://huggingface.co/CohereLabs/aya-expanse-8b)
- **Discussion:** [1](https://huggingface.co/CohereLabs/aya-expanse-8b/discussions/17) · [2](https://huggingface.co/CohereLabs/aya-expanse-8b/discussions/13)
- **Popularity:** 469 Hugging Face likes · 12,051 recent downloads · licence on record: cc-by-nc-4.0

## Where to watch

- huggingface.co/CohereLabs
- huggingface.co/utter-project
- huggingface.co/swiss-ai
- huggingface.co/BSC-LT
- huggingface.co/aisingapore
- huggingface.co/tokyotech-llm
- huggingface.co/sarvamai
- r/LocalLLaMA
- r/LanguageTechnology
