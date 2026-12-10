# Tiny language models (100-600M)

*Family: [Tiny, TinyML & on-device](README.md) · 35 entries · maturity: moving-fast · researched 2026-12-10*

Small decoder-only text generators (roughly 100M to 600M parameters, a few hundred MB or less quantized) meant to be fine-tuned for one narrow job or to run on phones, Raspberry Pis and browsers.

**Uses:** fine-tune into a narrow classifier or extractor; on-device text rewriting and short answers; drafting model for speculative decoding; game NPC and toy chat; tool-call and JSON emitters after fine-tuning; teaching and interpretability experiments

## State of play

The band is now crowded with credible open options: Google's Gemma 3 270M, Liquid AI's LFM2.5 230M/350M, IBM Granite 4.0 350M, TII's Falcon-H1-Tiny (90M-0.6B), Hugging Face SmolLM2 135M/360M and Qwen3-0.6B, which is by far the most downloaded. Everyone ships these as bases to fine-tune, not as general assistants: general knowledge is poor, they hallucinate freely and follow multi-step instructions badly, and every vendor's own pitch is 'tune it for your task'. Architecture is diversifying away from plain transformers (Liquid's hybrid conv/attention, Falcon-H1's transformer+Mamba, Baguettotron's 80-layer deep-thin design, RWKV-7). Licences are the real trap: Gemma and Falcon use custom terms, LFM has a revenue threshold, and Meta's MobileLLM line is non-commercial and gated, while SmolLM2, Qwen and Granite are plain Apache-2.0. Practitioners repeatedly point out that for pure classification a fine-tuned small encoder or even scikit-learn on n-grams can match these, so a 270M-600M decoder is worth it mainly when you also need generation or JSON output. The 1B tier above this band (Gemma 3 1B, Llama 3.2 1B, Qwen3-1.7B, SmolLM2-1.7B, Granite 4.0 H 1B, TinyLlama) is where most phone and Raspberry Pi chat actually runs, and download counts on the Hub are dominated by CI and tutorial pins (Llama 3.2 1B, TinyLlama, Qwen3) rather than by recommendation.

## What's still missing

No small model in this band is reliable at open-ended factual Q&A or multi-step instructions; the open gap is an instruction-following ~300M model with a clean Apache-2.0 licence, strong multilingual coverage and trustworthy JSON output without fine-tuning.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Baguettotron (321M) and baguettotron-600m](#baguettotron-321m-and-baguettotron-600m) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Ettin decoders (17M to 1B)](#ettin-decoders-17m-to-1b) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [Falcon-H1-0.5B-Instruct](#falcon-h1-05b-instruct) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple, phone | Falcon-LLM License (custom) | maintained |
| [Falcon-H1-Tiny (90M family)](#falcon-h1-tiny-90m-family) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, apple, phone | Falcon-LLM License (custom, permissive-with-conditions) | active |
| [Gemma 3 1B (instruction-tuned)](#gemma-3-1b-instruction-tuned) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Gemma Terms of Use (custom; gated on Hugging Face) | maintained |
| [Gemma 3 270M](#gemma-3-270m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Gemma Terms of Use (custom; gated, manual approval on Hugging Face) | active |
| [Gemma 3n E2B](#gemma-3n-e2b) | neural-model | 2 GB | ≤16 GB | phone, cpu, nvidia, apple | Gemma Terms of Use (custom; gated) | maintained |
| [Granite 4.0 350M (and H-350M)](#granite-40-350m-and-h-350m) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [Granite 4.0 H 1B](#granite-40-h-1b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [Hunyuan-0.5B-Instruct](#hunyuan-05b-instruct) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Tencent Hunyuan community licence (custom; check card for regional limits) | maintained |
| [KLM 1.6-Chat](#klm-16-chat) | neural-model | 0.2 GB | ≤16 GB | cpu, browser, phone | Apache-2.0 | active |
| [LFM2-350M / LFM2-700M](#lfm2-350m--lfm2-700m) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, npu | LFM Open License (custom; Hub tag 'other'; free below a revenue threshold) | maintained |
| [LFM2.5-230M](#lfm25-230m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, npu | LFM Open License v1.0 (custom; free below a US$10M annual-revenue threshold) | active |
| [LFM2.5-350M](#lfm25-350m) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, npu | LFM Open License v1.0 (custom; free below a US$10M annual-revenue threshold, separate terms above it) | active |
| [Llama 3.2 1B Instruct](#llama-32-1b-instruct) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Llama 3.2 Community Licence (custom; gated) | maintained |
| [MobileLLM-R1 360M / 950M](#mobilellm-r1-360m--950m) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | FAIR Noncommercial Research License (gated; manual approval) | maintained |
| [nanochat d32](#nanochat-d32) | neural-model | 8.7 GB | ≤16 GB | nvidia, apple, cpu, browser | MIT | maintained |
| [nanowhale-100m](#nanowhale-100m) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Pleias-RAG-350M](#pleias-rag-350m) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Qwen3-0.6B](#qwen3-06b) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | active |
| [Qwen3-1.7B](#qwen3-17b) | neural-model | 1.1 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | active |
| [Qwen3.5-0.8B](#qwen35-08b) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [RWKV-7 'Goose' G1 0.1B / 0.4B](#rwkv-7-goose-g1-01b--04b) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | active |
| [SmolLM2 135M / 360M](#smollm2-135m--360m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | maintained |
| [SmolLM2-1.7B-Instruct](#smollm2-17b-instruct) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | maintained |
| [Supra2-100M-Instruct](#supra2-100m-instruct) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [AMD-Llama-135m](#amd-llama-135m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, amd | Apache-2.0 | stale |
| [GPT-2 small (124M)](#gpt-2-small-124m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | MIT | stale |
| [h2o-danube3-500m-chat](#h2o-danube3-500m-chat) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | stale |
| [MobileLLM 125M / 350M](#mobilellm-125m--350m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone | FAIR Noncommercial Research License (gated) | stale |
| [OpenELM 270M](#openelm-270m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apple sample code licence (custom, non-OSI) | stale |
| [Pythia 70M / 160M](#pythia-70m--160m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [Qwen2.5-0.5B-Instruct](#qwen25-05b-instruct) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | superseded |
| [SmolLM 135M / 360M (v1)](#smollm-135m--360m-v1) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 | superseded |
| [TinyLlama 1.1B Chat](#tinyllama-11b-chat) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | stale |

## Entries

### Baguettotron (321M) and baguettotron-600m

**neural-model** · by PleIAs (Pleias) · 321M (80 layers) and 608M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** A small reasoning model with an unusually deep 80-layer, thin design, trained on 200B tokens of the fully open synthetic SYNTH dataset, with built-in thinking traces, encyclopedic memorisation of Wikipedia vital articles and grounded RAG. A 600M version followed in 2026 and a MoE variant exists.
- **Good at:** Open, reproducible data lineage; reasoning-style answers and grounded retrieval-augmented answering at tiny size; French and English.
- **Weak at:** Code is explicitly not its strength; narrow benchmarks of its own; little ecosystem outside Pleias.
- **Research note (no link, unverified):** Mostly discussed as a research curiosity because of the depth-over-width design and open data.
- **Links:** [Hugging Face](https://huggingface.co/PleIAs/Baguettotron)
- **Popularity:** 271 Hugging Face likes · 1,500 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Baguettotron has been successfully fine-tuned for a variety of tasks including text classification and poetry writing .” [source](https://huggingface.co/PleIAs/Baguettotron)

### Ettin decoders (17M to 1B)

**neural-model** · by Johns Hopkins CLSP · 17M to 1B (150M card checked) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-07 · maintained

- **What it does:** A paired open suite of ModernBERT-style encoders and decoders trained on identical data so the two architectures can be compared directly; the decoders are tiny causal LMs.
- **Good at:** Clean, fully open, same-recipe encoder/decoder pair for research and for fine-tuning small classifiers or generators.
- **Weak at:** Base models, not chat assistants; research-oriented.
- **What people say:** Users cite the Ettin paper as research on encoder versus decoder tradeoffs, with encoders favored for classification and extraction and decoders for text generation.
- **Links:** [Hugging Face](https://huggingface.co/jhu-clsp/ettin-decoder-150m) · [Paper](https://arxiv.org/abs/2507.11412)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44709629)
- **Popularity:** 6 Hugging Face likes · 2,888 recent downloads · licence on record: mit

### Falcon-H1-0.5B-Instruct

**neural-model** · by TII (Technology Innovation Institute) · 0.5B (521M) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Falcon-LLM License (custom) · released 2025-05 · maintained

- **What it does:** The smallest member of the first Falcon-H1 hybrid (attention plus Mamba-2) generation, aimed at long context at low memory.
- **Good at:** Long-context handling for its size thanks to the hybrid design.
- **Weak at:** Overtaken by Falcon-H1-Tiny and by Qwen3 at similar sizes; custom licence.
- **What people say:** One thread reports that the current transformers release did not load the model, and that it worked only after installing transformers from source at a development version. Another notes that the custom llama.cpp branch also failed for GGUF conversion. A user asks about the training data, and the maintainers point to the technical report.
- **Links:** [Hugging Face](https://huggingface.co/tiiuae/Falcon-H1-0.5B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [tiiuae/Falcon-H1-0.5B-Base](https://huggingface.co/tiiuae/Falcon-H1-0.5B-Base)
- **Discussion:** [1](https://huggingface.co/tiiuae/Falcon-H1-0.5B-Instruct/discussions/3) · [2](https://huggingface.co/tiiuae/Falcon-H1-0.5B-Instruct/discussions/5)
- **Popularity:** 35 Hugging Face likes · 7,316 recent downloads · licence on record: other

### Falcon-H1-Tiny (90M family)

**neural-model** · by TII (Technology Innovation Institute) · 90M to 600M (90M base/instruct/coder/tool-calling, 100M multilingual, R-0.6B reasoning) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Falcon-LLM License (custom, permissive-with-conditions) · released 2026-01 · active

- **What it does:** A family of hybrid transformer + Mamba models down to 90M parameters with specialised siblings: instruct, coder, tool-calling, multilingual and a 0.6B reasoning model. Works in transformers, llama.cpp, ollama, vLLM and MLX.
- **Good at:** One of the few sub-100M models that is a usable instruction follower; a ready-made tool-calling 90M and coder 90M.
- **Weak at:** Custom licence rather than Apache; newer and less field-tested; English-centric apart from the multilingual variant.
- **What people say:** Posted to HN with its technical blog but drew no comments; there is little independent field feedback yet.
- **Links:** [Hugging Face](https://huggingface.co/tiiuae/Falcon-H1-Tiny-90M-Instruct) · [Home](https://huggingface.co/spaces/tiiuae/tiny-h1-blogpost)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46638176)
- **Popularity:** 50 Hugging Face likes · 7,386 recent downloads · licence on record: other

### Gemma 3 1B (instruction-tuned)

**neural-model** · by Google · 1.0B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Gemma Terms of Use (custom; gated on Hugging Face) · released 2025-03 · maintained

- **What it does:** The smallest text-only Gemma 3 chat model, with 32k context and QAT builds; by far the most downloaded sub-2B Gemma and the usual next step up from Gemma 3 270M.
- **Good at:** A usable small chat and summarisation model on phones and Raspberry Pi class boards; huge tooling and fine-tune ecosystem.
- **Weak at:** Weak knowledge and reasoning; Gemma licence is not OSI open and the repo is gated.
- **What people say:** Users run Gemma 3 1B with llama.cpp on consumer GPUs and find it fast. It is recommended as a quantized 1B model for small-footprint use, and for the tiny tier alongside Phi-4-mini for classification.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3-1b-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-3-1b-pt](https://huggingface.co/google/gemma-3-1b-pt); others here built on it: [Distil-NPC (Gemma 3 270M and 1B)](../robotics-games-simulation/npc-dialogue-fine-tunes.md#distil-npc-gemma-3-270m-and-1b), [distil-ai-slop-detector (Gemma 3 270M)](../documents-text/ai-text-slop-detection.md#distil-ai-slop-detector-gemma-3-270m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48933456) · [2](https://news.ycombinator.com/item?id=47020988) · [3](https://news.ycombinator.com/item?id=46765335)
- **Popularity:** 1,402 Hugging Face likes · 194,964 recent downloads · licence on record: gemma
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49791762)

### Gemma 3 270M

**neural-model** · by Google · 270M (268M, mostly embeddings) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Gemma Terms of Use (custom; gated, manual approval on Hugging Face) · released 2025-08 · active

- **What it does:** A very small Gemma 3 text model designed from the start to be fine-tuned for one task, with a large 262k-token vocabulary that takes most of the parameters. Ships base, instruction-tuned and QAT builds plus ONNX, LiteRT and GGUF conversions.
- **Good at:** Being a cheap, fast fine-tuning target for classification, extraction and short structured output; fits in a ~240 MB download; runs at interactive speed on phones.
- **Weak at:** General knowledge and instruction following out of the box; does not reliably emit JSON from prompting alone; full fine-tuning can use more memory than people expect because of the big embedding table.
- **What people say:** On Hacker News the Gemma team lead says it is built to be fine-tuned, not used raw. Testers call it screamingly fast and fun but a wild hallucinator (one transcript has it naming Everest as every ranked mountain), and one developer found it would not produce JSON from a plain prompt. A Hub user reported a full fine-tune on a 16 GB T4 crashing, and a community PR claims over a thousand glitch tokens in the tokenizer.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3-270m) · [Home](https://developers.googleblog.com/en/introducing-gemma-3-270m/)
- **Family** (as declared on Hugging Face): others here built on it: [Gemma 3 270M and T5Gemma 2](../documents-text/summarization.md#gemma-3-270m-and-t5gemma-2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44902148) · [2](https://huggingface.co/google/gemma-3-270m/discussions/31) · [3](https://huggingface.co/google/gemma-3-270m/discussions/34)
- **Popularity:** 1,168 Hugging Face likes · 77,526 recent downloads · licence on record: gemma
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50347338) · [2](https://news.ycombinator.com/item?id=50342593) · [3](https://news.ycombinator.com/item?id=48709078)

### Gemma 3n E2B

**neural-model** · by Google · 5.4B raw, about 2B effective params · needs about 2 GB of memory (estimate) · runs on phone, cpu, nvidia, apple · licence: Gemma Terms of Use (custom; gated) · released 2025-06 · maintained

- **What it does:** A phone-targeted multimodal Gemma (text, image, audio, video input) that uses per-layer embeddings so its memory footprint is near a 2B model.
- **Good at:** Audio and image understanding on phones in about 2 GB.
- **Weak at:** Custom licence; large download compared with true 300M models.
- **What people say:** Phone users report Gemma 3n E2B runs well offline and handles quick everyday questions and image description, though one found it weak at reasoning. Another runs it on a CPU server to summarize RSS articles with good results.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3n-E2B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 3n E2B / E4B](../vision/small-vision-language-models-image-chat.md#gemma-3n-e2b--e4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47784287) · [2](https://news.ycombinator.com/item?id=45812165) · [3](https://news.ycombinator.com/item?id=44396296)
- **Popularity:** 339 Hugging Face likes · 26,351 recent downloads · licence on record: gemma
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44573735) · [2](https://news.ycombinator.com/item?id=44389341)

### Granite 4.0 350M (and H-350M)

**neural-model** · by IBM · 350M (352M transformer; 340M hybrid 'H' Mamba variant) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** IBM's Granite 4.0 'Nano' language models: a plain transformer and a hybrid Mamba-2 variant, tuned with SFT, RL and merging for instruction following and tool calling. LiteRT-LM and GGUF builds exist.
- **Good at:** Clean Apache-2.0 licence with enterprise backing; tool calling and instruction following for the size; long-context-friendly hybrid variant.
- **Weak at:** Less community mindshare and fewer fine-tune recipes than Qwen or Gemma at the same size.
- **What people say:** A few Hub threads praise it as 'powerful' for its size and one reports uninitialized-weights warnings on load.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-4.0-350m) · [Home](https://huggingface.co/blog/ibm-granite/granite-4-nano)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-4.0-350m-base](https://huggingface.co/ibm-granite/granite-4.0-350m-base); others here built on it: [Granite Docling V2 (500M and 2B)](../documents-text/document-ocr-and-parsing-small-vlms.md#granite-docling-v2-500m-and-2b)
- **Discussion:** [1](https://huggingface.co/ibm-granite/granite-4.0-350m/discussions)
- **Popularity:** 77 Hugging Face likes · 22,685 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48709078)

### Granite 4.0 H 1B

**neural-model** · by IBM · 1.46B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** The 1B hybrid Mamba-2/transformer Granite 4.0 model with an instruction-tuned and base release, sitting above the 350M Nano in the same family.
- **Good at:** Enterprise-friendly Apache-2.0 licence, tool calling and long context at low memory.
- **Weak at:** Smaller community and fewer fine-tune recipes than Qwen.
- **What people say:** One user found IBM's small Granite models quick, accurate and good at tool calling, and said they are good candidates for coding tools.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-4.0-h-1b)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-4.0-h-1b-base](https://huggingface.co/ibm-granite/granite-4.0-h-1b-base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45773619)
- **Popularity:** 150 Hugging Face likes · 9,332 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48095984)

### Hunyuan-0.5B-Instruct

**neural-model** · by Tencent · 0.5B (539M) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Tencent Hunyuan community licence (custom; check card for regional limits) · released 2025-07 · maintained

- **What it does:** A 0.5B dense Hunyuan model with fast/slow thinking modes and long context, also used as a base (for example a compact HTML-extraction model from OpenDataLab).
- **Good at:** Long-context handling at tiny size; Chinese and English.
- **Weak at:** Custom licence; small English-language community.
- **Research note (no link, unverified):** Appears mainly as a base for other projects rather than in direct discussions.
- **Links:** [Hugging Face](https://huggingface.co/tencent/Hunyuan-0.5B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [tencent/Hunyuan-0.5B-Pretrain](https://huggingface.co/tencent/Hunyuan-0.5B-Pretrain)
- **Popularity:** 61 Hugging Face likes · 1,962 recent downloads

### KLM 1.6-Chat

**neural-model** · by MinimaLabs · 99M params · needs about 0.2 GB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 · released 2026-11-28 · active

- **What it does:** Small English chat model with tool calling and a 32K context window, built as a hybrid of Gated DeltaNet-2 and attention layers and tuned for conversation, instruction following and reasoning.
- **Good at:** Following detailed instructions and multi-turn chat, and making function calls, for a model of its size.
- **Weak at:** Knowledge-heavy and arithmetic tasks such as MMLU and GSM8K, and some harder instruction benchmarks; it is English-only and can still fall into repetitive loops on some prompts.
- **What people say:** Users ask for GGUF builds for Ollama or llama.cpp, and a reply says there are no plans yet and suggests a fork. One thread reports that the KV cache was not allocated when run on Kaggle T4 GPUs, and the authors reply by thanking the reporter. One commenter calls it the best small chat model they have tried.
- **Links:** [Hugging Face](https://huggingface.co/MinimaLabs/KLM-1.6-Chat)
- **Family** (as declared on Hugging Face): fine-tuned from [MinimaLabs/KLM-1.6](https://huggingface.co/MinimaLabs/KLM-1.6)
- **Discussion:** [1](https://huggingface.co/MinimaLabs/KLM-1.6-Chat/discussions/2) · [2](https://huggingface.co/MinimaLabs/KLM-1.6-Chat/discussions/3) · [3](https://huggingface.co/MinimaLabs/KLM-1.6-Chat/discussions/1)
- **Popularity:** 72 Hugging Face likes · 1,060 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It is a 99M-parameter hybrid of Gated DeltaNet-2 and attention with tool calling and a 32K context window.” [source](https://huggingface.co/MinimaLabs/KLM-1.6-Chat)

### LFM2-350M / LFM2-700M

**neural-model** · by Liquid AI · 354M and 742M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, npu · licence: LFM Open License (custom; Hub tag 'other'; free below a revenue threshold) · released 2025-07 · maintained

- **What it does:** The previous Liquid hybrid conv-plus-attention generation, multilingual (English, Arabic, Chinese, French, German, Japanese, Korean, Spanish), with a task-tuned Extract variant. Still widely pulled (hundreds of thousands of Hub downloads for the 350M).
- **Good at:** Fast CPU and phone decode, eight-language coverage at 350M, and a ready-made extraction fine-tune.
- **Weak at:** Custom, non-OSI licence; little world knowledge; superseded by LFM2.5 for new work.
- **Research note (no link, unverified):** Hub activity (about 363K downloads for 350M, 120K for 700M) shows it is still used as the stable LFM base.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2-350M) · [Paper](https://arxiv.org/abs/2511.23404)
- **Family** (as declared on Hugging Face): superseded by [LFM2.5 350M](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#lfm25-350m); others here built on it: [LFM2-350M-ENJP-MT](../documents-text/machine-translation.md#lfm2-350m-enjp-mt), [LFM2-350M-Extract and LFM2-1.2B-Extract](../agents-safety/memory-extraction-and-query-expansion.md#lfm2-350m-extract-and-lfm2-12b-extract), [LFM2-350M-PII-Extract-JP](../documents-text/pii-detection-and-scrubbing.md#lfm2-350m-pii-extract-jp)
- **Popularity:** 260 Hugging Face likes · 16,792 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “They are particularly suited for agentic tasks, data extraction, RAG, creative writing, and multi-turn conversations.” [source](https://huggingface.co/LiquidAI/LFM2-350M)

### LFM2.5-230M

**neural-model** · by Liquid AI · 230M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, npu · licence: LFM Open License v1.0 (custom; free below a US$10M annual-revenue threshold) · released 2026-06 · active

- **What it does:** Liquid's smallest model, distilled from LFM2.5-350M and tuned with multi-stage reinforcement learning for agentic tool use and extraction. Base and GGUF builds are published.
- **Good at:** Tightest CPU, Raspberry Pi and phone budgets; the vendor positions it for tool use and structured extraction.
- **Weak at:** Same limits as other sub-300M models: little world knowledge and weak multi-step reasoning.
- **What people say:** One user found LFM2.5-230M far more usable than FunctionGemma without fine-tuning, though still not quite usable for their needs. They would like a future LFM3-230M.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-230M)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2.5-230M-Base](https://huggingface.co/LiquidAI/LFM2.5-230M-Base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49568989)
- **Popularity:** 324 Hugging Face likes · 10,677 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Built for agentic tasks: Distilled from LFM2.5-350M and refined with multi-stage reinforcement learning, making it well-suited for tool use and data extraction.” [source](https://huggingface.co/LiquidAI/LFM2.5-230M)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Built for agentic tasks: Distilled from LFM2.5-350M and refined with multi-stage reinforcement learning, making it well-suited for tool use and data extraction.” [source](https://huggingface.co/LiquidAI/LFM2.5-230M)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It is not recommended for reasoning-heavy workloads such as advanced math, code generation, or creative writing.” [source](https://huggingface.co/LiquidAI/LFM2.5-230M)

### LFM2.5-350M

**neural-model** · by Liquid AI · 350M (355M) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, npu · licence: LFM Open License v1.0 (custom; free below a US$10M annual-revenue threshold, separate terms above it) · released 2026-03 · active

- **What it does:** A hybrid short-convolution plus attention model built for on-device use, extended to 28T tokens of pretraining and then reinforcement-learning tuned for tool use and structured extraction. Day-one llama.cpp, MLX and vLLM support; the same size also has ColBERT, embedding and Extract variants.
- **Good at:** Fast CPU and phone decode, low memory (vendor says under 1 GB), tool calling and data extraction after light tuning.
- **Weak at:** World knowledge and long reasoning; the custom licence is not OSI open; ecosystem tooling is thinner than for Qwen or Gemma.
- **What people say:** In the thread on the 2.6B sibling, one commenter says LFM's training and post-training target reliable tiny models in a way other families do not, while another says LiquidAI models have never worked well for them in practice. Little hands-on discussion of the 350M itself was found.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-350M) · [Home](https://www.liquid.ai/blog/lfm2-5-350m-no-size-left-behind)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2.5-350M-Base](https://huggingface.co/LiquidAI/LFM2.5-350M-Base); others here built on it: [LFM2.5-350M ONNX](../ecosystems-hubs-catalogs/browser-runtimes-webllm-transformers-js-litert-lm.md#lfm25-350m-onnx)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49173107) · [2](https://news.ycombinator.com/item?id=47596047)
- **Popularity:** 450 Hugging Face likes · 79,165 recent downloads · licence on record: other

### Llama 3.2 1B Instruct

**neural-model** · by Meta · 1.24B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Llama 3.2 Community Licence (custom; gated) · released 2024-09 · maintained

- **What it does:** Meta's pruned-and-distilled 1B Llama for on-device assistants, eight officially supported languages, 128k context.
- **Good at:** Broad runtime support everywhere (llama.cpp, ExecuTorch, MLX); common default test and draft model.
- **Weak at:** Custom licence with an acceptable-use policy and gating; outclassed by Qwen3 and Gemma 3 at the same size.
- **What people say:** Users use Llama 3.2 1B as a draft model for speculative decoding with a 70B model and as a LoRA fine-tuning base for function calling. One found the MLC q4f16 build produced incoherent output, which they attributed to quantization.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct)
- **Family** (as declared on Hugging Face): others here built on it: [BrickGPT](../generation-image-3d-animation/voxel-and-brick-models.md#brickgpt), [Skywork-Reward-V2 (0.6B and 1B models)](../agents-safety/ensembles-voting-and-mixture-of-agents-with-small-models.md#skywork-reward-v2-06b-and-1b-models), [llama-midi (dx2102)](../generation-video-music-sound/text-to-midi-and-symbolic-music.md#llama-midi-dx2102), [Regex-AI-Llama-3.2-1B](../documents-text/text-to-regex-and-spreadsheet-formula-generation.md#regex-ai-llama-32-1b), [Fine-tuned small LLMs for stance (Llama-3.2-1B stance fine-tunes)](../documents-text/stance-detection-and-argument-mining.md#fine-tuned-small-llms-for-stance-llama-32-1b-stance-fine-tunes)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46460724) · [2](https://news.ycombinator.com/item?id=44116419) · [3](https://news.ycombinator.com/item?id=44770815)
- **Popularity:** 2,049 Hugging Face likes · 1,412,466 recent downloads · licence on record: llama3.2
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49269821)

### MobileLLM-R1 360M / 950M

**neural-model** · by Meta (FAIR) · 360M and 950M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: FAIR Noncommercial Research License (gated; manual approval) · released 2025-09 · maintained

- **What it does:** Sub-billion reasoning models from Meta's MobileLLM line focused on math, coding and scientific reasoning at phone scale.
- **Good at:** Short chain-of-thought reasoning in a tiny footprint, for research and prototyping.
- **Weak at:** Non-commercial gated licence means you cannot ship it in a product; tiny download counts show little adoption.
- **Research note (no link, unverified):** Interest is mostly academic; the licence is the thing people mention.
- **Links:** [Hugging Face](https://huggingface.co/facebook/MobileLLM-R1-360M)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/MobileLLM-R1-360M-base](https://huggingface.co/facebook/MobileLLM-R1-360M-base)
- **Popularity:** 23 Hugging Face likes · 3,475 recent downloads · licence on record: other

### nanochat d32

**neural-model** · by Andrej Karpathy · about 2B (d32) params · needs about 8.7 GB of memory (estimate) · runs on nvidia, apple, cpu, browser · licence: MIT · released 2025-10 · maintained

- **What it does:** A full-stack minimal ChatGPT-style training and inference repo; the d32 checkpoint is the released model, with WebGPU browser demos.
- **Good at:** Teaching and reproducing the whole pretrain-to-chat pipeline cheaply.
- **Weak at:** A hobby-scale model, not a competitor to commercial small models.
- **Research note (no link, unverified):** Hub shows about 39K downloads and several community WebGPU demos.
- **Links:** [Hugging Face](https://huggingface.co/karpathy/nanochat-d32)
- **Popularity:** 98 Hugging Face likes · 1,423 recent downloads · licence on record: mit

### nanowhale-100m

**neural-model** · by Hugging Face (SmolLM team) · 110M total (mixture of experts) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** A roughly 110M-parameter chat model that implements the DeepSeek-V4 architecture at miniature scale, with multi-head latent attention and a small mixture of experts. It was trained from scratch and then fine-tuned on a public chat dataset.
- **Good at:** A compact example of a recent mixture-of-experts attention design that can be run and studied locally at very small size.
- **Weak at:** The repository ships its own modelling files for the DeepSeek-V4-style layers, so loading it depends on that custom code. It is a research-scale chat model rather than a general assistant.
- **What people say:** One commenter says they enjoy the DeepSeek-V4-style architecture at this scale on modest hardware and has tried the base version, though they are still early in understanding it. Another asked whether a model this small can produce logical English.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/nanowhale-100m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48142260) · [2](https://news.ycombinator.com/item?id=48504032)

### Pleias-RAG-350M

**neural-model** · by PleIAs (Pleias) · 350M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** A retrieval-augmented-generation specialist trained on commons data that answers from supplied sources with citations, in several European languages. GGUF and MLX builds exist.
- **Good at:** Grounded, cited answers over supplied passages on CPU-only boxes.
- **Weak at:** Not a general chatbot; only as good as the retrieval feeding it.
- **Research note (no link, unverified):** Small but steady interest from people building offline document assistants.
- **Links:** [Hugging Face](https://huggingface.co/PleIAs/Pleias-RAG-350M)
- **Family** (as declared on Hugging Face): fine-tuned from [PleIAs/Pleias-350m-Preview](https://huggingface.co/PleIAs/Pleias-350m-Preview)
- **Popularity:** 33 Hugging Face likes · 840 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Pleias-RAG-350M is a specialized language model using a series of special tokens to process a structured input (query and sources) and generate a structured output (reasoning sequence and answer with sources).” “Pleias-RAG-350M generates a specific reasoning sequences incorporating several proto-agentic abilities for RAG applications.” [source](https://huggingface.co/PleIAs/Pleias-RAG-350M)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Once integrated into a RAG system, Pleias-RAG-350M can also be use in a broader range of non-conversational use cases including user support or educational assistance.” [source](https://huggingface.co/PleIAs/Pleias-RAG-350M)

### Qwen3-0.6B

**neural-model** · by Alibaba Qwen · 0.6B (0.75B with embeddings) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** The smallest dense Qwen3 model, with switchable thinking and non-thinking modes and 100+ language coverage. It is the single most downloaded model in this band, often used as the student or base for fine-tunes.
- **Good at:** The strongest all-rounder at this size by community consensus: good tooling everywhere, multilingual, clean licence, quick to fine-tune for classification and routing.
- **Weak at:** Invents categories when asked to classify without constrained output; thinking mode can ramble; facts are unreliable.
- **What people say:** A June 2026 HN thread on fine-tuning it to categorize questions drew praise for its speed and niche, with several commenters noting an embedding model plus a classifier head, ModernBERT, or even scikit-learn would do the same job, and others suggesting grammar-constrained decoding to stop invented labels.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-0.6B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base); others here built on it: [LittleLamb 0.3B Tool-Calling](../agents-safety/tool-function-calling-small-llms.md#littlelamb-03b-tool-calling), [NobodyWho](../robotics-games-simulation/npc-dialogue-fine-tunes.md#nobodywho), [Qwen3Guard-Gen (0.6B / 4B / 8B)](../agents-safety/safety-and-content-moderation-guards.md#qwen3guard-gen-06b--4b--8b), [Qwen3Guard-Stream (0.6B / 4B / 8B)](../agents-safety/safety-and-content-moderation-guards.md#qwen3guard-stream-06b--4b--8b), [Skywork-Reward-V2-Qwen3-0.6B](../agents-safety/judges-and-reward-models.md#skywork-reward-v2-qwen3-06b), [Tencent Yuanbao Reranker (0.4B to 8B)](../retrieval-embeddings/rerankers.md#tencent-yuanbao-reranker-04b-to-8b) and 13 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=48623434)
- **Popularity:** 1,843 Hugging Face likes · 12,643,068 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50681419) · [2](https://news.ycombinator.com/item?id=50651074) · [3](https://news.ycombinator.com/item?id=50555403)

### Qwen3-1.7B

**neural-model** · by Alibaba Qwen · 1.7B (2.0B with embeddings) params · needs about 1.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** The 1.7B dense Qwen3 with switchable thinking mode and 100+ languages, a common fine-tune and speculative-decoding target.
- **Good at:** Strong all-rounder for its size with clean licence and universal tooling.
- **Weak at:** Thinking mode can ramble; factual recall is limited.
- **What people say:** Users recommend the Q4_K_M quant of Qwen3-1.7B at this size and use it for narrow jobs like classification, simple summarization and translation rather than open chat. One runs it beside other models in a local markdown knowledge-base setup.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-1.7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-1.7B-Base](https://huggingface.co/Qwen/Qwen3-1.7B-Base); others here built on it: [qmd-query-expansion language variants (Japanese, Russian, Qwen3.5-2B, LFM2.5)](../documents-text/query-rewriting.md#qmd-query-expansion-language-variants-japanese-russian-qwen35-2b-lfm25), [GRAM / GRAM-R2 generative reward models](../agents-safety/judges-and-reward-models.md#gram--gram-r2-generative-reward-models), [MOSS-SoundEffect v2.0](../generation-video-music-sound/sound-effects-generation.md#moss-soundeffect-v20), [OpenMed Qwen3 WSP-Clinical (0.6B and 1.7B)](../mid-size-single-job-llms/medical-llms.md#openmed-qwen3-wsp-clinical-06b-and-17b), [FormulaLM (Qwen3-1.7B GGUF)](../documents-text/text-to-regex-and-spreadsheet-formula-generation.md#formulalm-qwen3-17b-gguf), [herald-cleanup-1.7B](../how-people-use-them-app-level-categories/dictation-transcript-clean-up-and-rewrite-models.md#herald-cleanup-17b) and 6 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=48710032) · [2](https://news.ycombinator.com/item?id=47594903) · [3](https://news.ycombinator.com/item?id=48619045)
- **Popularity:** 625 Hugging Face likes · 2,345,565 recent downloads · licence on record: apache-2.0

### Qwen3.5-0.8B

**neural-model** · by Alibaba Qwen · 0.8B (0.87B including vision) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** A natively multimodal (image + text) successor in the Qwen line, just above this band's size ceiling but widely used as the next step up from Qwen3-0.6B. Many fine-tunes, including 'decision model' conversions, start from it.
- **Good at:** Small multimodal and document tasks on phones; a popular base for task-specific tuning.
- **Weak at:** Larger than the other entries here; still a tiny model with the usual factual and reasoning limits.
- **What people say:** Users find Qwen3.5-0.8B a fun, usable small model for experiments, but report heavy hallucination on factual questions. One ran it on an old thin-client iGPU, and it was slow but usable for simple chat.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-0.8B-Base](https://huggingface.co/Qwen/Qwen3.5-0.8B-Base); others here built on it: [OvisOCR3](../documents-text/document-ocr-and-parsing-small-vlms.md#ovisocr3), [Holo3.1 (0.8B, 4B, 9B)](../agents-safety/gui-action-and-computer-use-agent-models-ui-tars-fara-holo-ui-venus-ma.md#holo31-08b-4b-9b), [Hindsight (agent memory system) and hs-decide-1-flash](../agents-safety/memory-extraction-and-query-expansion.md#hindsight-agent-memory-system-and-hs-decide-1-flash), [Umless-Lite-0.8B (and Umless app)](../how-people-use-them-app-level-categories/dictation-transcript-clean-up-and-rewrite-models.md#umless-lite-08b-and-umless-app), [ColQwen3.5-0.8B / 2B Embedding (leo-vnuuet)](../retrieval-embeddings/visual-document-retrieval.md#colqwen35-08b--2b-embedding-leo-vnuuet), [vLLM Semantic Router d3 decision models (d3-edge, d3-lite, d3-nano, d3-mini)](../documents-text/zero-shot-and-few-shot-text-classification.md#vllm-semantic-router-d3-decision-models-d3-edge-d3-lite-d3-nano-d3-mini)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50681419) · [2](https://news.ycombinator.com/item?id=50471963)
- **Popularity:** 861 Hugging Face likes · 1,811,347 recent downloads · licence on record: apache-2.0

### RWKV-7 'Goose' G1 0.1B / 0.4B

**neural-model** · by BlinkDL / RWKV community · 0.1B and 0.4B (family goes to 13B) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** A recurrent (non-transformer) architecture with constant memory per token and no KV cache, with small G1 checkpoints for edge devices and GGUF ports for llama.cpp.
- **Good at:** Constant-memory inference at any context length; strong for its size according to its community.
- **Weak at:** Smaller tooling ecosystem and fewer fine-tune recipes than transformers.
- **What people say:** An HN commenter on the TinyStories thread said RWKV-7 0.1B 'blows away' other models of its size in coherence; enthusiasts keep it alive but it is a niche choice.
- **Links:** [Hugging Face](https://huggingface.co/BlinkDL/rwkv7-g1)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42576755)
- **Popularity:** 259 Hugging Face likes · 87,661 recent downloads · licence on record: apache-2.0

### SmolLM2 135M / 360M

**neural-model** · by Hugging Face (HuggingFaceTB) · 135M and 360M (also 1.7B) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** Fully open small models trained on a curated mix (FineWeb-Edu, code, math) with open data recipes, with base and Instruct versions and GGUF/ONNX conversions. The 135M instruct is among the most downloaded tiny chat models.
- **Good at:** A permissively licensed, well-documented baseline that runs in a browser tab or on a Pi; popular for fine-tuning demos and structured-output experiments.
- **Weak at:** Mostly English; factual accuracy and long instructions are weak; it is two generations behind the newest small models.
- **What people say:** When it launched, HN commenters asked mainly about multilingual support, browser use and fine-tuning, and one questioned why anyone would want it when Wikipedia fits on a phone; Simon Willison ran it in WebGPU for structured generation.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct) · [Paper](https://arxiv.org/abs/2502.02737) · [Home](https://simonwillison.net/2024/Nov/2/smollm2/)
- **Family** (as declared on Hugging Face): quantized from [HuggingFaceTB/SmolLM2-135M](https://huggingface.co/HuggingFaceTB/SmolLM2-135M); others here built on it: [SmolVLM-256M](../tiny-tinyml-on-device/tiny-image-backbones-and-zero-shot.md#smolvlm-256m), [Turnsense](../speech-audio/end-of-turn-turn-taking-detection.md#turnsense)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42024661)
- **Popularity:** 472 Hugging Face likes · 821,453 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43716768)

### SmolLM2-1.7B-Instruct

**neural-model** · by Hugging Face (HuggingFaceTB) · 1.7B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** The largest SmolLM2, with ONNX and transformers.js builds and open data recipes; used for in-browser demos.
- **Good at:** Permissive, well-documented, runs in a browser tab.
- **Weak at:** English-centric; behind Qwen3-1.7B and Gemma 3 1B.
- **What people say:** Users run SmolLM2-1.7B-Instruct in the browser through WebGPU builds and through Ollama from GGUF conversions. It is primarily English-language.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct) · [Paper](https://arxiv.org/abs/2502.02737)
- **Family** (as declared on Hugging Face): quantized from [HuggingFaceTB/SmolLM2-1.7B](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42040965) · [2](https://news.ycombinator.com/item?id=42025143) · [3](https://news.ycombinator.com/item?id=42025114)
- **Popularity:** 776 Hugging Face likes · 212,586 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42344779)

### Supra2-100M-Instruct

**neural-model** · by SupraLabs · 100M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** A 100M-parameter instruction-tuned English chat model, pretrained from scratch on web text with a Qwen3-style architecture and a 32,768-token tokenizer. A GGUF export is published alongside the safetensors weights.
- **Good at:** Very small download and memory use for simple English chat and short answers, with a GGUF file for llama.cpp-style runners.
- **Weak at:** The context window is 2K tokens and the pretraining is English-focused, so long documents and other languages are outside what the model card describes.
- **What people say:** Users ask which datasets were used for fine-tuning, and a reply names FineWeb-Edu and DCLM as the pretraining text. One thread calls the model poor at coding, and the maintainers reply that it is aimed at efficiency rather than code. Another user asks for benchmarks or an eval harness to compare against their own 100M model.
- **Links:** [Hugging Face](https://huggingface.co/SupraLabs/Supra2-100M-Instruct)
- **Discussion:** [1](https://huggingface.co/SupraLabs/Supra2-100M-Instruct/discussions/1) · [2](https://huggingface.co/SupraLabs/Supra2-100M-Instruct/discussions/2) · [3](https://huggingface.co/SupraLabs/Supra2-100M-Instruct/discussions/4)

### AMD-Llama-135m

**neural-model** · by AMD · 135M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: Apache-2.0 · released 2024-07 · stale

- **What it does:** A 135M Llama-architecture model trained on AMD hardware, released together with a code variant as a draft model for speculative decoding of larger Llama models.
- **Good at:** Cheap draft model for speculative decoding.
- **Weak at:** Weak as a standalone assistant.
- **Research note (no link, unverified):** Niche; mentioned mostly in speculative-decoding tutorials.
- **Links:** [Hugging Face](https://huggingface.co/amd/AMD-Llama-135m)
- **Popularity:** 121 Hugging Face likes · 6,858 recent downloads · licence on record: apache-2.0

### GPT-2 small (124M)

**neural-model** · by OpenAI (community mirror on Hugging Face) · 124M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: MIT · released 2019 · stale

- **What it does:** The original open 124M-parameter English language model, still used as a reference model for tutorials, perplexity filtering and teaching.
- **Good at:** Universal tool support and a stable reference point.
- **Weak at:** Poor coherence by modern standards.
- **What people say:** The TinyStories paper thread points out that GPT-2 small rarely stays coherent beyond a few words and that modern 100M-scale models are far better.
- **Links:** [Hugging Face](https://huggingface.co/openai-community/gpt2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42576755)
- **Popularity:** 3,779 Hugging Face likes · 30,690,053 recent downloads · licence on record: mit

### h2o-danube3-500m-chat

**neural-model** · by H2O.ai · 500M (514M) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2024-07 · stale

- **What it does:** A Llama-style 500M chat model trained on 6T tokens, aimed at phones.
- **Good at:** Permissive licence, simple Llama architecture that every runtime supports.
- **Weak at:** Not updated since mid-2024; newer 270M-600M models beat it.
- **Research note (no link, unverified):** Still downloaded often (a few hundred thousand pulls) but not discussed much now.
- **Links:** [Hugging Face](https://huggingface.co/h2oai/h2o-danube3-500m-chat)
- **Popularity:** 44 Hugging Face likes · 339,443 recent downloads · licence on record: apache-2.0

### MobileLLM 125M / 350M

**neural-model** · by Meta (FAIR) · 125M, 350M (also 600M, 1B) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: FAIR Noncommercial Research License (gated) · released 2024-10 · stale

- **What it does:** The deep-and-thin sub-billion architecture paper with shared embedding/LM-head weights and grouped-query attention, released with checkpoints.
- **Good at:** An influential design recipe for tiny models and a research baseline.
- **Weak at:** Non-commercial licence; superseded in practice by SmolLM2, Gemma 3 270M and LFM.
- **What people say:** The 2024 HN thread was sceptical about real-world use ('slightly improved, probably still not good enough') and asked what the use case was beyond autocomplete; people also asked which phone apps could run it.
- **Links:** [Hugging Face](https://huggingface.co/facebook/MobileLLM-125M) · [Repo](https://github.com/facebookresearch/MobileLLM) · [Paper](https://arxiv.org/abs/2402.14905)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40915005)
- **Popularity:** 1,472 GitHub stars · 139 Hugging Face likes · 383 recent downloads · licence on record: other

### OpenELM 270M

**neural-model** · by Apple · 270M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apple sample code licence (custom, non-OSI) · released 2024-04 · stale

- **What it does:** Apple's layer-wise-scaled efficient LM family (270M to 3B) released with training code and MLX conversions.
- **Good at:** Research reference for parameter allocation across layers.
- **Weak at:** Weak by current standards and custom licence; no updates since 2024.
- **Research note (no link, unverified):** Few current users; it is mostly cited as a historical comparison.
- **Links:** [Hugging Face](https://huggingface.co/apple/OpenELM-270M-Instruct)
- **Popularity:** 146 Hugging Face likes · 734 recent downloads · licence on record: apple-amlr

### Pythia 70M / 160M

**neural-model** · by EleutherAI · 70M and 160M (up to 12B) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-02 · stale

- **What it does:** A scaling-suite of models trained on the same data in the same order, with many checkpoints and seeds, built for interpretability and training-dynamics research.
- **Good at:** Reproducible research, interpretability and training-dynamics experiments; a classic test model.
- **Weak at:** Not useful for end-user tasks; surpassed by every modern small model.
- **Research note (no link, unverified):** Heavily downloaded (over a million pulls for 160M) because CI pipelines and research code use it as a stand-in model.
- **Links:** [Hugging Face](https://huggingface.co/EleutherAI/pythia-160m)
- **Popularity:** 50 Hugging Face likes · 1,374,557 recent downloads · licence on record: apache-2.0

### Qwen2.5-0.5B-Instruct

**neural-model** · by Alibaba Qwen · 0.5B (494M) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2024-09 · superseded

- **What it does:** The previous-generation small Qwen, still heavily downloaded as a default test model and as the base of many tool-call and tiny-agent fine-tunes.
- **Good at:** Mature tooling, many existing fine-tunes and quantizations.
- **Weak at:** Superseded by Qwen3-0.6B and Qwen3.5-0.8B for new work.
- **Research note (no link, unverified):** A 2026 roundup (found in search) still lists it as the go-to sub-500M model for on-device work, which matches its download count; newer threads favour Qwen3-0.6B.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-0.5B](https://huggingface.co/Qwen/Qwen2.5-0.5B); others here built on it: [xVerify (0.5B to 32B)](../agents-safety/answer-verifiers-and-process-reward-models-math-verify-general-verifie.md#xverify-05b-to-32b), [arabic-ocr-post-correction-0.5b](../documents-text/ocr-quality-estimation-and-post-correction.md#arabic-ocr-post-correction-05b), [LiveKit turn-detector](../speech-audio/end-of-turn-turn-taking-detection.md#livekit-turn-detector), [SpatialLM](../vision/room-layout-estimation.md#spatiallm), [compactsummary-0.5b](../documents-text/summarization.md#compactsummary-05b)
- **Popularity:** 761 Hugging Face likes · 3,398,663 recent downloads · licence on record: apache-2.0

### SmolLM 135M / 360M (v1)

**neural-model** · by Hugging Face (HuggingFaceTB) · 135M and 360M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 · released 2024-07 · superseded

- **What it does:** The first SmolLM release, trained on the Cosmopedia-based SmolLM-Corpus. Replaced by SmolLM2 but still downloaded in volume because many tutorials pin it.
- **Good at:** Reproducing older tutorials and benchmarks.
- **Weak at:** Everything SmolLM2 improved on; prefer SmolLM2 for new work.
- **Research note (no link, unverified):** Current community attention has moved to SmolLM2, Gemma 3 270M and Qwen3-0.6B.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolLM-135M)
- **Popularity:** 279 Hugging Face likes · 216,750 recent downloads · licence on record: apache-2.0

### TinyLlama 1.1B Chat

**neural-model** · by TinyLlama project (StatNLP, SUTD) · 1.1B params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2023-12 · stale

- **What it does:** A Llama-2-architecture 1.1B model trained on 3T tokens, then chat-tuned with UltraChat and UltraFeedback.
- **Good at:** Permissive licence, plain Llama architecture that every runtime handles, many existing quantisations.
- **Weak at:** Dated; not updated since early 2024 and beaten by every current 1B model.
- **Research note (no link, unverified):** Still pulled at massive volume (52M downloads on the Hub) because tutorials and CI pin it, not because people recommend it.
- **Links:** [Hugging Face](https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0)
- **Popularity:** 1,912 Hugging Face likes · 922,320 recent downloads · licence on record: apache-2.0

## Where to watch

- HuggingFaceTB, google (Gemma), LiquidAI, ibm-granite, tiiuae, PleIAs, Qwen on Hugging Face
- r/LocalLLaMA and r/LLMDevs
- Hacker News 'Show HN' small-model launches
- Simon Willison's blog
- unsloth and ggml-org GGUF conversions
