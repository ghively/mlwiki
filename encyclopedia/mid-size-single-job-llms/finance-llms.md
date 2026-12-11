# Finance LLMs

*Family: [Mid-size single-job LLMs](README.md) · 15 entries · maturity: early · researched 2026-12-02*

Models tuned on financial text and reasoning to analyse filings, answer finance questions, classify sentiment, and in some cases forecast market series.

**Uses:** Reading and Q and A over filings and statements; Financial sentiment tagging; Compliance-style checks; Candlestick or macro forecasting experiments

## State of play

The reasoning-tuned 7B to 8B models from China (Fin-R1, DianJin-R1, Fino1) are the open centre of gravity, all trained with SFT then RL on verifiable financial problems. FinBERT from 2019 is still the most downloaded finance model on the Hub by far, which shows how much real work is plain sentiment classification. New 2026 pieces are time-series foundation models for markets (Kronos, EXAONE Forecast for Finance) and small community fine-tunes on Gemma 4. Licensing is murky: Fin-R1's Hub card has no licence field although its badge says Apache-2.0, FinBERT is non-commercial, and Fino1 is gated research-only. Larger finance MoE fine-tunes (Fastino Nemotron, Qwen3.8-27B finance) do not fit 16 GB.

## What's still missing

No Western open finance LLM under 16 GB with a clean permissive licence and recent training; the good ones are 7B Chinese-lab reasoning models. The newest finance MoE fine-tunes (Fastino Nemotron 3.5 Lightning, about 18.7 GB at IQ4_XS; Qwen3.8-27B-finance) exceed 16 GB. Nothing here replaces a calculator for numbers; pair the model with QuantLib-style tools. Fastino-Nemotron-3.5-Lightning-Finance (31.6B MoE, Apache-2.0, 2026-08) is the newest popular finance model but is too large for 16 GB even quantised, so it is excluded.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DianJin-R1-32B (Q4_K_M)](#dianjin-r1-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | MIT | maintained |
| [DianJin-R1-7B](#dianjin-r1-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT | maintained |
| [EXAONE Forecast for Finance 1.0](#exaone-forecast-for-finance-10) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | EXAONE licence (custom; code under a different licence) | active |
| [Fin-R1](#fin-r1) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 per badge; Hub licence field was blank (a thread asks for one) | maintained |
| [FinanceGemma-E4B](#financegemma-e4b) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, apple, amd, phone | Apache-2.0 | active |
| [FinBERT (ProsusAI)](#finbert-prosusai) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple, browser, phone | CC-BY-NC-SA-4.0 (non-commercial) | maintained |
| [FinGPT](#fingpt) | library | 5 GB | ≤16 GB | nvidia, cpu, apple | MIT | maintained |
| [Fino1-8B](#fino1-8b) | neural-model | 5.5 GB | ≤16 GB | cpu, nvidia, apple, amd | Llama 3.1 community licence; gated, research use only | maintained |
| [Kronos (mini / small / base)](#kronos-mini--small--base) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [OpenBB](#openbb) | tool-app | 0.5 GB | ≤16 GB | cpu | see repo LICENSE (GitHub lists 'other') | active |
| [OVHaiLLM Qwen-Open-Finance-R-8B and Llama-Open-Finance-8B](#ovhaillm-qwen-open-finance-r-8b-and-llama-open-finance-8b) | neural-model | 5.2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (Qwen version, gated download); Llama 3.1 licence (Llama version) | maintained |
| [QuantLib](#quantlib) | library | 0.1 GB | ≤16 GB | cpu | QuantLib licence (BSD-style; GitHub lists 'other') | active |
| [WiroAI-Finance-Qwen-1.5B](#wiroai-finance-qwen-15b) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | maintained |
| [AdaptLLM finance-LLM / finance-chat](#adaptllm-finance-llm--finance-chat) | neural-model | 4.7 GB | ≤16 GB | cpu, nvidia, apple, amd | not stated on the card (LLaMA-1 derived) | superseded |
| [instruction-pretrain finance-Llama3-8B](#instruction-pretrain-finance-llama3-8b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Llama 3 licence | stale |

## Entries

### DianJin-R1-32B (Q4_K_M)

**neural-model** · by Qwen DianJin · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: MIT · released 2025-04 · maintained

- **What it does:** Financial reasoning 32B (Chinese and English); Q4_K_M GGUF is 19.9 GB.
- **Good at:** Financial QA and reasoning with CoT.
- **Weak at:** Chinese-financial emphasis; older.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/DianJin/DianJin-R1-32B)
- **Popularity:** 7 Hugging Face likes · 52 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “We propose DianJin-R1, a novel framework that enhances financial reasoning in LLMs through reasoning-augmented supervision and reinforcement learning.” [source](https://huggingface.co/DianJin/DianJin-R1-32B)

### DianJin-R1-7B

**neural-model** · by Alibaba Cloud (Qwen DianJin) · 7B (also 32B) params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT · released 2025-04 · maintained

- **What it does:** Qwen2.5-7B-Instruct fine-tuned on reasoning-augmented financial data (CFLUE, FinQA, a Chinese compliance corpus) and then GRPO with structure and accuracy rewards; a 32B sibling exists.
- **Good at:** Chinese compliance checks and finance QA at 7B under a permissive licence.
- **Weak at:** Chinese-centric data; the repo's open issues ask for more released data.
- **What people say:** Issues on the Qwen DianJin repo ask for the training sets (such as Fin-PRM) and for FinGuard-Bench; the project is still actively pushed (Nov 2026).
- **Links:** [Hugging Face](https://huggingface.co/DianJin/DianJin-R1-7B) · [Repo](https://github.com/aliyun/qwen-dianjin)
- **Discussion:** [1](https://github.com/aliyun/qwen-dianjin/issues/25)
- **Popularity:** 644 GitHub stars · 5 Hugging Face likes · 418 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “We propose DianJin-R1, a novel framework that enhances financial reasoning in LLMs through reasoning-augmented supervision and reinforcement learning.” [source](https://huggingface.co/DianJin/DianJin-R1-7B)
- **Discussions that name it:** [1](https://github.com/aliyun/qwen-dianjin/issues/8) · [2](https://github.com/aliyun/qwen-dianjin/issues/16) · [3](https://github.com/aliyun/qwen-dianjin/issues/44)

### EXAONE Forecast for Finance 1.0

**neural-model** · by LG AI Research · see card params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: EXAONE licence (custom; code under a different licence) · released 2026-10 · active

- **What it does:** A time-series foundation model for finance that replaces attention with a causal 1D convolution for time mixing and a pooling MLP for variate mixing, so cost grows linearly with length and number of series; pretrained on a synthetic financial corpus with heavy tails and regime shifts.
- **Good at:** Zero-shot forecasting of many series at once with low compute.
- **Weak at:** Custom non-Apache licence; brand new.
- **What people say:** One thread asks for a live forward-only evaluation and questions a model card claim that the model is the only finance-pretrained time-series model. The maintainers reply that the claim needs a correction.
- **Links:** [Hugging Face](https://huggingface.co/LG-AI-Research/EXAONE-Forecast-for-Finance-1.0) · [Repo](https://github.com/LGAI-Research/EXAONE-Forecast) · [Paper](https://arxiv.org/abs/2609.04239)
- **Discussion:** [1](https://huggingface.co/LG-AI-Research/EXAONE-Forecast-for-Finance-1.0/discussions/1)
- **Popularity:** 16 GitHub stars · 11 Hugging Face likes · 3,043 recent downloads · licence on record: other

### Fin-R1

**neural-model** · by SUFE-AIFLM-Lab (Shanghai University of Finance and Economics) with FinStep.AI · 7B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 per badge; Hub licence field was blank (a thread asks for one) · released 2025-03 · maintained

- **What it does:** Qwen2.5-7B-Instruct trained with SFT then RL on verifiable financial reasoning data (finance code, calculation, compliance, risk control, ESG); outputs a reasoning chain.
- **Good at:** Finance calculation and compliance-style reasoning at 7B, Chinese and English.
- **Weak at:** Chinese-first documentation; vendor-reported results only; no update since March 2025.
- **What people say:** GitHub issues are mostly deployment questions: hardware needs, a vLLM import error and a local deployment that could not read markdown files. A Hub thread asks for a licence to be added.
- **Links:** [Hugging Face](https://huggingface.co/SUFE-AIFLM-Lab/Fin-R1) · [Repo](https://github.com/SUFE-AIFLM-Lab/Fin-R1) · [Paper](https://arxiv.org/abs/2503.16252)
- **Discussion:** [1](https://huggingface.co/SUFE-AIFLM-Lab/Fin-R1/discussions/6) · [2](https://github.com/SUFE-AIFLM-Lab/Fin-R1/issues/8)
- **Popularity:** 826 GitHub stars · 231 Hugging Face likes · 1,213 recent downloads
- **Discussions that name it:** [1](https://github.com/SUFE-AIFLM-Lab/Fin-R1/issues/7) · [2](https://github.com/SUFE-AIFLM-Lab/Fin-R1/issues/3) · [3](https://github.com/SUFE-AIFLM-Lab/Fin-R1/issues/2) · [4](https://github.com/SUFE-AIFLM-Lab/Fin-R1/issues/1) · [5](https://github.com/SUFE-AIFLM-Lab/Fin-R1/issues/12)

### FinanceGemma-E4B

**neural-model** · by naazimsnh02 (community) · about 4B effective params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd, phone · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Gemma 4 E4B fine-tuned on Finance-Instruct-500k and Sujet-Finance-Instruct-177k, aimed at finance Q and A and sentiment/text classification.
- **Good at:** A very small finance assistant that runs on a phone or laptop.
- **Weak at:** One-person fine-tune; no independent evaluation.
- **Research note (no link, unverified):** GGUFs exist (mradermacher) with small download counts; nothing substantive found.
- **Links:** [Hugging Face](https://huggingface.co/mradermacher/FinanceGemma-E4B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [naazimsnh02/FinanceGemma-E4B](https://huggingface.co/naazimsnh02/FinanceGemma-E4B)
- **Popularity:** 1 Hugging Face likes · 4,677 recent downloads · licence on record: apache-2.0

### FinBERT (ProsusAI)

**neural-model** · by Prosus AI · 110M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, browser, phone · licence: CC-BY-NC-SA-4.0 (non-commercial) · released 2019 · maintained

- **What it does:** BERT-base further trained on financial text and fine-tuned on Financial PhraseBank to label sentences positive, negative or neutral.
- **Good at:** Fast financial sentiment tagging on CPU; far more downloaded than any finance LLM.
- **Weak at:** Sentiment only, English only, short texts; non-commercial licence.
- **What people say:** Used as a sentiment step in market-news pipelines, such as a dashboard that merges headlines with price data. Converting a fine-tuned copy to TensorFlow Lite kept the size about the same and quantized outputs drifted, and a user hit a load error in the setup notebook.
- **Links:** [Hugging Face](https://huggingface.co/ProsusAI/finbert) · [Repo](https://github.com/ProsusAI/finBERT) · [Paper](https://arxiv.org/abs/1908.10063)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47196059) · [2](https://news.ycombinator.com/item?id=44151487) · [3](https://github.com/ProsusAI/finBERT/issues/14)
- **Popularity:** 2,294 GitHub stars · 1,295 Hugging Face likes · 3,328,524 recent downloads · licence on record: cc-by-nc-sa-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FinBERT is a pre-trained NLP model to analyze sentiment of financial text.” “It is built by further training the BERT language model in the finance domain, using a large financial corpus and thereby fine-tuning it for financial sentiment classification.” [source](https://huggingface.co/ProsusAI/finbert)
- **Discussions that name it:** [1](https://github.com/ProsusAI/finBERT/issues/19) · [2](https://github.com/ProsusAI/finBERT/issues/41) · [3](https://github.com/ProsusAI/finBERT/issues/15) · [4](https://github.com/ProsusAI/finBERT/issues/5)

### FinGPT

**library** · by AI4Finance Foundation · LoRA adapters on 7B to 8B bases params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2023 · maintained

- **What it does:** Open-source financial LLM project: LoRA adapters for Llama 2, ChatGLM2 and Llama 3 for sentiment, forecasting (Dow 30), and multitask finance, plus training scripts.
- **Good at:** Cheap domain adaptation recipes and a widely recognised brand.
- **Weak at:** Adapters are on aged bases; quality varies by task; some downstream GGUFs are unofficial.
- **What people say:** Practitioners note that FinGPT embeddings can feed downstream prediction tasks, which closed APIs do not expose. Others call it a cheap open route to fine-tuning, and one user reports a data download that ran for a day with no output.
- **Links:** [Hugging Face](https://huggingface.co/FinGPT) · [Repo](https://github.com/AI4Finance-Foundation/FinGPT)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39810134) · [2](https://news.ycombinator.com/item?id=39810036) · [3](https://github.com/AI4Finance-Foundation/FinGPT/issues/70)
- **Popularity:** 21,755 GitHub stars · licence on record: MIT

### Fino1-8B

**neural-model** · by TheFinAI (Fin-AI) · 8B (also 14B 'Fin-o1') params · needs about 5.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Llama 3.1 community licence; gated, research use only · released 2025-02 · maintained

- **What it does:** Llama-3.1-8B fine-tuned on financial reasoning paths (FinQA-derived) from the Fino1 study of 16 LLMs on complex financial tasks.
- **Good at:** Financial table and numeric reasoning research.
- **Weak at:** Gated, 'must not be used for personalised investment advice or automated decisions without human oversight' per the card.
- **Research note (no link, unverified):** GGUFs exist from third parties but access is gated.
- **Links:** [Hugging Face](https://huggingface.co/mradermacher/Fino1-8B-GGUF) · [Paper](https://arxiv.org/abs/2502.08127)
- **Family** (as declared on Hugging Face): quantized from [TheFinAI/Fino1-8B](https://huggingface.co/TheFinAI/Fino1-8B)
- **Popularity:** 472 recent downloads · licence on record: llama3.1

### Kronos (mini / small / base)

**neural-model** · by NeoQuasar (Tsinghua-linked researchers) · mini, small, base (see card) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-08 · active

- **What it does:** A foundation model for the 'language' of candlesticks: a tokenizer turns OHLCV bars into hierarchical tokens and a decoder-only transformer pre-trained on 12 billion K-line records from 45 exchanges forecasts them zero-shot.
- **Good at:** Candlestick forecasting experiments and as a base to fine-tune on a market of your own.
- **Weak at:** Not a language model; markets are noisy and results are research-grade.
- **What people say:** Very widely downloaded; the discussions show users asking how to fine-tune, how to classify with it, and an arena for agents built on it.
- **Links:** [Hugging Face](https://huggingface.co/NeoQuasar/Kronos-base) · [Repo](https://github.com/shiyu-coder/Kronos) · [Paper](https://arxiv.org/abs/2508.02739)
- **Discussion:** [1](https://huggingface.co/NeoQuasar/Kronos-base/discussions/3)
- **Popularity:** 48,443 GitHub stars · 333 Hugging Face likes · 681,818 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/shiyu-coder/Kronos/issues/78) · [2](https://github.com/shiyu-coder/Kronos/issues/299)

### OpenBB

**tool-app** · by OpenBB · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: see repo LICENSE (GitHub lists 'other') · released 2021 · active

- **What it does:** Open data platform for analysts, quants and AI agents: one interface to market, macro and filings data that a local model can query as tools.
- **Good at:** Feeding a local finance LLM real data instead of memory.
- **Weak at:** Data platform, not a model; check the licence before commercial use.
- **What people say:** Users describe OpenBB as an open-source alternative to the Bloomberg Terminal. One post says it has shut down and open-sourced its codebase, and a developer's static scan flagged its blocking requests calls in the main thread.
- **Links:** [Repo](https://github.com/openbq-org/OpenBB)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46663549) · [2](https://news.ycombinator.com/item?id=49874684) · [3](https://news.ycombinator.com/item?id=46682717)
- **Popularity:** 76,002 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Open Data Platform by OpenBB (ODP) is the open-source toolset that helps data engineers integrate proprietary, licensed, and public data sources into downstream applications like AI copilots and research dashboards.” “ODP operates as the "connect once, consume everywhere" infrastructure layer that consolidates and exposes data to multiple surfaces at once: Python environments for quants, OpenBB Workspace and Excel for analysts, MCP servers for AI agents, and REST APIs for other applications.” [source](https://github.com/openbq-org/OpenBB)
- **When to use it, from the project's page** (picked by a model, not rewritten): “While the Open Data Platform provides the open-source data integration foundation, OpenBB Workspace offers the enterprise UI for analysts to visualize datasets and leverage AI agents.” [source](https://github.com/openbq-org/OpenBB)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49912964)

### OVHaiLLM Qwen-Open-Finance-R-8B and Llama-Open-Finance-8B

**neural-model** · by OVHcloud · 8B params · needs about 5.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (Qwen version, gated download); Llama 3.1 licence (Llama version) · released 2025-10 · maintained

- **What it does:** European finance-domain fine-tunes (English, French, German) of Qwen3-8B and Llama-3.1-8B from a cloud provider, built for question answering and financial analysis.
- **Good at:** Finance Q&A and explanation in EU languages; permissive licence on the Qwen build.
- **Weak at:** Gated download; no independent evaluation; plain Q&A tuning rather than reasoning traces.
- **Research note (no link, unverified):** Modest likes (17 and 50) and a few thousand downloads; three Hub demo Spaces exist.
- **Links:** [Hugging Face](https://huggingface.co/OVHaiLLM/Qwen-Open-Finance-R-8B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-8B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-8b)
- **Popularity:** 18 Hugging Face likes · 89 recent downloads · licence on record: apache-2.0

### QuantLib

**library** · by QuantLib community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: QuantLib licence (BSD-style; GitHub lists 'other') · released 2000 · active

- **What it does:** The classic C++ library (with Python bindings) for pricing options, bonds and curves; the deterministic tool an LLM should call instead of doing arithmetic itself.
- **Good at:** Exact, auditable derivative and fixed-income calculations.
- **Weak at:** Steep learning curve; not an ML model.
- **What people say:** Users say the SWIG Python bindings for QuantLib are quite good, and QuantLib is listed among ready-made finance libraries for numerical work.
- **Links:** [Repo](https://github.com/lballabio/QuantLib) · [Home](https://www.quantlib.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=7682397) · [2](https://news.ycombinator.com/item?id=7870700)
- **Popularity:** 7,827 GitHub stars

### WiroAI-Finance-Qwen-1.5B

**neural-model** · by WiroAI · 1.5B params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** Finance fine-tune of a 1.5B Qwen model, the smallest finance chat model with a permissive licence in the Hub top results.
- **Good at:** Runs on a phone or Raspberry-class board; basic finance explanation.
- **Weak at:** Little reasoning depth; narrow evidence of quality.
- **Research note (no link, unverified):** Small following (25 likes, low downloads).
- **Links:** [Hugging Face](https://huggingface.co/WiroAI/WiroAI-Finance-Qwen-1.5B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Math-1.5B](https://huggingface.co/Qwen/Qwen2.5-Math-1.5B)
- **Popularity:** 25 Hugging Face likes · 72 recent downloads · licence on record: apache-2.0

### AdaptLLM finance-LLM / finance-chat

**neural-model** · by AdaptLLM (Microsoft Research / Peking University) · 7B (13B also) params · needs about 4.7 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: not stated on the card (LLaMA-1 derived) · released 2023 · superseded

- **What it does:** LLaMA-1-7B continued-pretrained with the 'reading comprehension' transformation of domain corpora, a method that restores prompting ability after domain pretraining; finance-chat adds instruction tuning.
- **Good at:** Historically a clean demonstration that a 7B can compete with BloombergGPT-scale models on finance tasks.
- **Weak at:** LLaMA-1 base, 2k-token context, no updates.
- **Research note (no link, unverified):** Cited as a method paper (ICLR 2024).
- **Links:** [Hugging Face](https://huggingface.co/AdaptLLM/finance-LLM) · [Paper](https://huggingface.co/papers/2309.09530)
- **Popularity:** 155 Hugging Face likes · 175 recent downloads

### instruction-pretrain finance-Llama3-8B

**neural-model** · by Microsoft Research / instruction-pretrain (community) · 8B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Llama 3 licence · released 2024-06 · stale

- **What it does:** Llama-3-8B continued-pretrained on finance text with synthetic instruction data (the instruction pre-training method).
- **Good at:** Finance vocabulary and short Q&A.
- **Weak at:** Old base model; pre-reasoning era; no tool use.
- **Research note (no link, unverified):** Still downloaded as GGUF by QuantFactory (hundreds per month); superseded by Qwen3-based reasoning models.
- **Links:** [Hugging Face](https://huggingface.co/instruction-pretrain/finance-Llama3-8B)
- **Popularity:** 83 Hugging Face likes · 727 recent downloads · licence on record: llama3
- **How it works, from the project's page** (picked by a model, not rewritten): “We explore supervised multitask pre-training by proposing *Instruction Pre-Training*, a framework that scalably augments massive raw corpora with instruction-response pairs to pre-train language models.” [source](https://huggingface.co/instruction-pretrain/finance-Llama3-8B)

## Where to watch

- huggingface.co/SUFE-AIFLM-Lab
- huggingface.co/DianJin
- huggingface.co/TheFinAI
- huggingface.co/NeoQuasar
- github.com/AI4Finance-Foundation
- github.com/aliyun/qwen-dianjin
- r/LocalLLaMA
- r/algotrading
