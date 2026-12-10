# Book and long-document summarisation

*Family: [Long-tail domains](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Condenses very long text (chapters, books, reports) into a shorter summary that keeps the main points, using chunking workflows, long-context models or extractive ranking.

**Uses:** Summarising a book or long report offline and privately; Chapter-by-chapter study notes; Skimming legal or technical documents; First-pass triage of large document sets

## State of play

Two families exist. Older purpose-built long-input models (LED, LongT5, PEGASUS-X fine-tuned on BookSum, by pszemraj) summarise whole chapters with 16k-token windows and still get downloaded, but they are from 2022 and have version pin gotchas. Since 2025 most people use a small instruction-tuned LLM with a long context (Qwen3.5-4B, Qwen3-4B-Instruct-2507, Gemma 4 E4B, SmolLM3, Granite 4.0 hybrids, Falcon-H1) driven by a map-reduce style workflow. The BooookScore study found that hierarchical merging gives more coherent summaries while incremental updating keeps more detail, and that open models trailed closed ones on coherence at that time. Classic extractive methods (TextRank via sumy, summa, PyTextRank) remain useful as cheap pre-filters. Evaluating faithfulness and coherence on book-length text is still unsolved, and the research found little recent forum discussion of local book summarisation.

## What's still missing

No small open model purpose-built and trained for faithful book-length abstractive summarisation in 2026; the BookSum models are from 2022. Long-context claims in configs are not the same as usable context, and there is no cheap, trusted local metric for coherence and faithfulness at book length.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BART-large-CNN](#bart-large-cnn) | neural-model | 1.6 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Falcon-H1 (up to 7B)](#falcon-h1-up-to-7b) | neural-model | 4.5 GB | ≤16 GB | cpu, nvidia, apple | Falcon LLM licence (listed as other on the Hub) | maintained |
| [Gemma 4 26B-A4B-it (UD-Q4_K_M)](#gemma-4-26b-a4b-it-ud-q4_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Gemma 4 31B-it (Q4_K_M)](#gemma-4-31b-it-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Gemma 4 E4B (instruction-tuned)](#gemma-4-e4b-instruction-tuned) | neural-model | 5 GB | ≤16 GB | nvidia, apple, phone, cpu, amd | Apache-2.0 | active |
| [Granite 4.0-H-Tiny](#granite-40-h-tiny) | neural-model | 4.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [PyTextRank and summa](#pytextrank-and-summa) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)](#qwen3-30b-a3b-instruct-2507-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3.5-35B-A3B (Q4_K_M)](#qwen35-35b-a3b-q4_k_m) | neural-model | 24 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3.5-4B and Qwen3-4B-Instruct-2507](#qwen35-4b-and-qwen3-4b-instruct-2507) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [RWKV-7 G1](#rwkv-7-g1) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [SmolLM3-3B](#smollm3-3b) | neural-model | 2.2 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [sumy](#sumy) | classical-method | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [BooookScore workflows (hierarchical merging and incremental updating)](#booookscore-workflows-hierarchical-merging-and-incremental-updating) | library | ? | ? | cpu | MIT | stale |
| [led-large-book-summary](#led-large-book-summary) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 and BSD-3-Clause | stale |
| [long-t5-tglobal-base-16384-book-summary](#long-t5-tglobal-base-16384-book-summary) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 and BSD-3-Clause (dual tags on the card) | stale |

## Entries

### BART-large-CNN

**neural-model** · by Meta AI · 406M params · needs about 1.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-03 · maintained

- **What it does:** Classic abstractive news summariser, still heavily downloaded; used as a chunk summariser inside map-reduce pipelines.
- **Good at:** Fast, cheap summaries of short passages (about 1k tokens).
- **Weak at:** Short input window and news-style bias; not for whole books by itself.
- **What people say:** Used as a summariser inside offline pipelines alongside Whisper and Silero VAD. One user says a fine-tuned bart-large-cnn summarises about as well as ChatGPT-3.5 for their product, and another found davinci-003 less impressive than bart-large-cnn on a Wikipedia summary test.
- **Links:** [Hugging Face](https://huggingface.co/facebook/bart-large-cnn)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44094933) · [2](https://news.ycombinator.com/item?id=38253660) · [3](https://news.ycombinator.com/item?id=33781568)
- **Popularity:** 1,653 Hugging Face likes · 1,014,389 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “BART is particularly effective when fine-tuned for text generation (e.g. summarization, translation) but also works well for comprehension tasks (e.g. text classification, question answering).” “You can use this model for text summarization.” [source](https://huggingface.co/facebook/bart-large-cnn)

### Falcon-H1 (up to 7B)

**neural-model** · by TII · 0.09B to 34B; 7B is 7.6B params · needs about 4.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Falcon LLM licence (listed as other on the Hub) · released 2025-05 · maintained

- **What it does:** Hybrid attention plus Mamba family with a 262,144-token context in its config, including tiny 90M and 0.5B variants.
- **Good at:** Very small and long-context-friendly variants.
- **Weak at:** Custom licence terms.
- **What people say:** A long third-party write-up benchmarks Falcon-H1-7B against Falcon3-7B on a single 24 GB GPU and shares a vLLM max-sequences tip. A reply notes that Arabic text uses more tokens with most tokenizers.
- **Links:** [Hugging Face](https://huggingface.co/tiiuae/Falcon-H1-7B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [tiiuae/Falcon-H1-7B-Base](https://huggingface.co/tiiuae/Falcon-H1-7B-Base)
- **Discussion:** [1](https://huggingface.co/tiiuae/Falcon-H1-7B-Instruct/discussions/4)
- **Popularity:** 36 Hugging Face likes · 9,059 recent downloads · licence on record: other

### Gemma 4 26B-A4B-it (UD-Q4_K_M)

**neural-model** · by Google · 26B (4B active) params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** MoE multimodal instruction model; only ~4B parameters active per token, so fast for its size.
- **Good at:** Speed on 32 GB machines, long documents, multilingual text.
- **Weak at:** All 26B of weights must still fit in memory.
- **What people say:** Commenters use Gemma 4 26B-A4B as a daily driver on a 16 GB RTX 4080, where its mixture-of-experts speed and a quantized KV cache keep a 32k context usable. On a small RISC-V board, one reports only a few tokens per second, though faster than dense models of the same family, at low power.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Gemma 4 26B-A4B-it (UD-Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#gemma-4-26b-a4b-it-ud-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50337615) · [2](https://news.ycombinator.com/item?id=49151178)
- **Popularity:** 1,344 Hugging Face likes · 5,271,584 recent downloads · licence on record: apache-2.0

### Gemma 4 31B-it (Q4_K_M)

**neural-model** · by Google · 31B params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-07 · active

- **What it does:** Dense multimodal instruction model; a general LLM used here as the capable local base for text tasks.
- **Good at:** Long context, multilingual text, image input, strong instruction following.
- **Weak at:** Needs 20+ GB with context; slower than MoE options.
- **What people say:** Commenters use Gemma 4 31B for chat and coding. One uses the QAT variant daily with opencode and reports much better speed after llama.cpp added MTP support. Other reports are less positive: one finds it slow on an M1 Max laptop, one suspects a chat-template problem, and one says it missed distant objects at lower image resolution, which raised the cost of a camera task.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/gemma-4-31B-it-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Gemma 4 31B-it (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#gemma-4-31b-it-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48560960) · [2](https://news.ycombinator.com/item?id=49100850) · [3](https://news.ycombinator.com/item?id=48727874) · [4](https://news.ycombinator.com/item?id=49527182)
- **Popularity:** 694 Hugging Face likes · 561,565 recent downloads · licence on record: apache-2.0

### Gemma 4 E4B (instruction-tuned)

**neural-model** · by Google · about 8B total including per-layer embeddings (effective 4B) params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, phone, cpu, amd · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Efficient multimodal Gemma with 131,072-token context in its config and LiteRT, MLX and GGUF builds for phones and laptops.
- **Good at:** Long-ish context on a 12 GB GPU or a phone; good instruction following for summaries.
- **Weak at:** Memory use grows with context; check template and thinking settings.
- **What people say:** Used locally for testing agent harnesses, and users say it handles basic PHP, Python, Bash and JS but struggles with SQL puzzles. One user reports the Gemma models answered a politically sensitive 1989 history question without refusing.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E4B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-E4B](https://huggingface.co/google/gemma-4-E4B); others here built on it: [OpenVINO model hub on Hugging Face (LLMs, Whisper, Kokoro, rerankers as -ov repos)](../ecosystems-hubs-catalogs/intel-geti-and-openvino-open-model-zoo.md#openvino-model-hub-on-hugging-face-llms-whisper-kokoro-rerankers-as--ov-repos), [Gemma-4-E4B Godot (bekoozkan)](../mid-size-single-job-llms/engine-verified-language-coders.md#gemma-4-e4b-godot-bekoozkan), [HeliosLM HDL E4B](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#helioslm-hdl-e4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50586372) · [2](https://news.ycombinator.com/item?id=50509455) · [3](https://news.ycombinator.com/item?id=50642968)
- **Popularity:** 1,984 Hugging Face likes · 3,782,915 recent downloads · licence on record: apache-2.0

### Granite 4.0-H-Tiny

**neural-model** · by IBM · 6.9B total (mixture of experts, hybrid Mamba) params · needs about 4.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Hybrid Mamba and transformer MoE model with a 131,072-token context in its config; its memory use grows slowly with context.
- **Good at:** Long documents with a light KV cache; enterprise-friendly licence.
- **Weak at:** Less community tooling than Qwen or Gemma.
- **What people say:** One thread reports that mlx-lm benchmarks use about 24 GB of RAM even on a short prompt, and the discussion links the cause to the SSD prefill method, with a pull request that chunks context. Another thread reports that LM Studio ended a session with a model failure, and the maintainers ask for the prompt and settings. One review praises speed on a 24 GB laptop but finds answers too long.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-4.0-h-tiny)
- **Discussion:** [1](https://huggingface.co/ibm-granite/granite-4.0-h-tiny/discussions/1) · [2](https://huggingface.co/ibm-granite/granite-4.0-h-tiny/discussions/2) · [3](https://huggingface.co/ibm-granite/granite-4.0-h-tiny/discussions/7)
- **Popularity:** 219 Hugging Face likes · 43,104 recent downloads · licence on record: apache-2.0

### PyTextRank and summa

**classical-method** · by Derwen / summanlp · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014 · maintained

- **What it does:** TextRank implementations for keyphrase extraction and extractive summaries; PyTextRank plugs into spaCy.
- **Good at:** Keyphrases and sentence ranking at negligible cost.
- **Weak at:** summa has had no commits since 2023.
- **What people say:** Users run into setup and language problems with PyTextRank: examples have thrown KeyError, imports have failed, and the noun-chunk step fails for some spaCy languages such as Russian. One report says the returned keyphrases include overlapping subsets of each other.
- **Links:** [Repo](https://github.com/DerwenAI/pytextrank)
- **Discussion:** [1](https://github.com/DerwenAI/pytextrank/issues/47) · [2](https://github.com/DerwenAI/pytextrank/issues/204) · [3](https://github.com/DerwenAI/pytextrank/issues/193) · [4](https://github.com/DerwenAI/pytextrank/issues/42)
- **Popularity:** 2,216 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=12634010)

### Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)

**neural-model** · by Alibaba Qwen · 30B (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** MoE instruction LLM with long native context; 18.6 GB Q4_K_M file.
- **Good at:** Fast long-document reading and summarising.
- **Weak at:** Older than Qwen3.5; no vision.
- **What people say:** Commenters report it runs fast on consumer hardware, including a 24 GB GPU and a 16 GB mini PC at reduced quantisation. Quality reports are mixed: one found the Q4 quant not great for coding, while another says it is fast enough for coding work and a third finds a Q3 quant surprisingly sharp.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#qwen3-30b-a3b-instruct-2507-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48566516) · [2](https://news.ycombinator.com/item?id=47370701) · [3](https://news.ycombinator.com/item?id=46537097) · [4](https://news.ycombinator.com/item?id=46526698) · [5](https://news.ycombinator.com/item?id=46522661)
- **Popularity:** 327 Hugging Face likes · 250,136 recent downloads · licence on record: apache-2.0

### Qwen3.5-35B-A3B (Q4_K_M)

**neural-model** · by Alibaba Qwen · 35B (3B active) params · needs about 24 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** MoE LLM with about 3B active parameters; 22 GB Q4_K_M file.
- **Good at:** Fast generation on unified memory, long documents.
- **Weak at:** Leaves little headroom on 32 GB with long context.
- **What people say:** One commenter finds it fast and reliable for routine copy-and-paste style coding tasks, and suggests it could be a good base for a fine-tune.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3.5-35B-A3B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3.5-35B-A3B (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#qwen35-35b-a3b-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49483277)
- **Popularity:** 874 Hugging Face likes · 463,634 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49918498)

### Qwen3.5-4B and Qwen3-4B-Instruct-2507

**neural-model** · by Alibaba Qwen · 4.66B (Qwen3.5-4B incl. vision) / 4.02B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** Small instruction-tuned LLMs with a 262,144-token context window according to their configs; widely quantised, so a Q4 build fits in about 3 GB plus context memory.
- **Good at:** Following a chunk-and-merge summarisation prompt; long context for whole chapters; huge GGUF and MLX ecosystem.
- **Weak at:** Long-context quality drops well before the maximum; thinking mode can burn tokens.
- **What people say:** Used as the baseline in many local-LLM summarisation setups; on-device apps such as an offline document reader on Android use even smaller Qwen3.5 models.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-4B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base); others here built on it: [Qwen3.5-4B-SFT-decompiler-O0 (community fine-tune)](../security-ops/neural-decompilation.md#qwen35-4b-sft-decompiler-o0-community-fine-tune), [EnAmouur Qwen3.5-4B BetterNote v1 (French meeting notes)](../documents-text/summarization.md#enamouur-qwen35-4b-betternote-v1-french-meeting-notes), [qwen3.5-4b-memory-v2 (ZeroMem)](../agents-safety/memory-extraction-and-query-expansion.md#qwen35-4b-memory-v2-zeromem), [chart2table-qwen3.5-4b-v1](../documents-text/chart-and-figure-to-data-table.md#chart2table-qwen35-4b-v1), [Transliteration 2.0 (UnimeType)](../documents-text/transliteration-romanisation-and-diacritic-restoration.md#transliteration-20-unimetype), [DR-Tulu2-4B](../agents-safety/memory-extraction-and-query-expansion.md#dr-tulu2-4b) and 15 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=47284668)
- **Popularity:** 1,276 Hugging Face likes · 3,014,678 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47295692)

### RWKV-7 G1

**neural-model** · by BlinkDL (RWKV community) · 0.1B to 13B (1.5B and 2.9B GGUFs common) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** Recurrent (attention-free) language models whose memory does not grow with input length, so very long documents cost constant state; third-party GGUF builds exist.
- **Good at:** Constant-memory long inputs on small machines.
- **Weak at:** Smaller ecosystem and instruction polish than the transformer families.
- **Research note (no link, unverified):** Downloads for the RWKV7-G1 repo are strong for a non-transformer.
- **Links:** [Hugging Face](https://huggingface.co/BlinkDL/rwkv7-g1)
- **Popularity:** 259 Hugging Face likes · 87,661 recent downloads · licence on record: apache-2.0

### SmolLM3-3B

**neural-model** · by Hugging Face · 3.08B params · needs about 2.2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** Fully open small instruct and reasoning model; config sets 65,536 positions.
- **Good at:** Open recipe and a small footprint; works in a chunked summary workflow.
- **Weak at:** Shorter native window than the Qwen models.
- **What people say:** Praised as a fully open small model that runs in llama.cpp and MLX once chat-template fixes landed, and one user shows it running on an iPhone with speech input and output. Early llama.cpp and Ollama builds lacked support until their runtimes were updated.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolLM3-3B)
- **Family** (as declared on Hugging Face): fine-tuned from [HuggingFaceTB/SmolLM3-3B-Base](https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45201174) · [2](https://news.ycombinator.com/item?id=44504715) · [3](https://news.ycombinator.com/item?id=44507822)
- **Popularity:** 1,086 Hugging Face likes · 142,179 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46351354)

### sumy

**classical-method** · by community (miso-belica) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2013-02 · maintained

- **What it does:** Python library and CLI for extractive summarisation (LexRank, TextRank, LSA, Luhn and more) of text and HTML pages.
- **Good at:** Instant, deterministic summaries on any machine; useful to shortlist sentences before an LLM pass.
- **Weak at:** Extractive only, so no rewriting or coherence across chapters.
- **What people say:** Standard answer in Ask HN threads for local summarisation tooling, along with the Hugging Face summarisation task docs.
- **Links:** [Repo](https://github.com/miso-belica/sumy) · [Home](https://miso-belica.github.io/sumy/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35917589)
- **Popularity:** 3,698 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Sumy contains command line utility for quick summarization of documents.” [source](https://github.com/miso-belica/sumy)
- **Discussions that name it:** [1](https://github.com/miso-belica/sumy/issues/13) · [2](https://github.com/miso-belica/sumy/pull/169) · [3](https://github.com/miso-belica/sumy/pull/100) · [4](https://github.com/miso-belica/sumy/pull/117)

### BooookScore workflows (hierarchical merging and incremental updating)

**library** · by UMass Amherst (Chang et al.) · n/a (prompting workflows) params · memory need unknown · runs on cpu · licence: MIT · released 2023-10 · stale

- **What it does:** Package and ICLR 2024 paper that generates book-length summaries with two chunking workflows and evaluates coherence. Hierarchical merging recursively merges chunk summaries; incremental updating revises a running summary.
- **Good at:** The clearest written reference for how to structure book summarisation with any LLM.
- **Weak at:** Built around closed models at the time; the metric itself relies on an LLM judge.
- **What people say:** The paper reports that incremental updating is less coherent but more detailed than hierarchical merging, which annotators sometimes preferred; the HN submission got almost no discussion.
- **Links:** [Repo](https://github.com/lilakk/BooookScore) · [Paper](https://arxiv.org/abs/2310.00785)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37935352)
- **Popularity:** 133 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/lilakk/BooookScore/pull/2) · [2](https://github.com/lilakk/BooookScore/issues/1) · [3](https://github.com/lilakk/BooookScore/issues/6) · [4](https://github.com/lilakk/BooookScore/issues/5) · [5](https://github.com/lilakk/BooookScore/issues/4)

### led-large-book-summary

**neural-model** · by community (pszemraj) · 460M params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 and BSD-3-Clause · released 2022-03 · stale

- **What it does:** Longformer Encoder-Decoder (allenai/led-large-16384) fine-tuned on BookSum for summarising long text; a base-size sibling also exists.
- **Good at:** Reasonable abstractive summaries of long passages with modest hardware; the most downloaded of the BookSum family.
- **Weak at:** Old; narrative-style output that can hallucinate details; no instruction following.
- **What people say:** A Hub discussion asks about RAM needs; the author answers that memory depends on the document and batching and that disk size is visible in the file list.
- **Links:** [Hugging Face](https://huggingface.co/pszemraj/led-large-book-summary)
- **Discussion:** [1](https://huggingface.co/pszemraj/led-large-book-summary/discussions/19)
- **Popularity:** 121 Hugging Face likes · 4,557 recent downloads · licence on record: apache-2.0

### long-t5-tglobal-base-16384-book-summary

**neural-model** · by community (pszemraj) · 248M params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 and BSD-3-Clause (dual tags on the card) · released 2022-06 · stale

- **What it does:** LongT5 base fine-tuned on BookSum to produce chapter-level summaries from up to 16k tokens; ONNX and Rust weights are published and a Transformers.js build exists.
- **Good at:** Small enough for CPU; long input window; easy to run in a browser via ONNX.
- **Weak at:** Card says models newer than transformers 4.22 had problems; outputs can turn to word salad on mismatched setups; short training-style summaries.
- **What people say:** A Hub discussion shows a user getting gibberish output; the author replied to update transformers and suggested the newer synthsumm models or PEGASUS-X; the user, testing on a CPU-only laptop, still got garbled text and the thread ends without a fix.
- **Links:** [Hugging Face](https://huggingface.co/pszemraj/long-t5-tglobal-base-16384-book-summary)
- **Discussion:** [1](https://huggingface.co/pszemraj/long-t5-tglobal-base-16384-book-summary/discussions/23)
- **Popularity:** 136 Hugging Face likes · 479 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co tag summarization (sort by recent)
- pszemraj and BEE-spoke-data Hub pages
- arXiv cs.CL long-context and book summarisation papers
- r/LocalLLaMA long-context threads
- LangChain and LlamaIndex summarisation chain docs
