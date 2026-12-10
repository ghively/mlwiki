# Summarization

*Family: [Documents & text](README.md) · 39 entries · maturity: moving-fast · researched 2026-12-02*

Shortens a document, transcript or conversation into a faithful, readable summary, either by picking key sentences (extractive) or by writing new text (abstractive).

**Uses:** meeting and call transcript summaries with action items; news, article and paper digests; long-document and book summaries; email and chat thread digests; private on-device summarisation of sensitive documents

## State of play

Summarization has split into three layers. Old fine-tuned seq2seq models (BART, PEGASUS, T5, LongT5, LED) are still downloaded in huge numbers but were trained in 2019-2023 on news, dialogue and book datasets and are frozen; their model cards now note the high-level transformers summarization pipeline is no longer supported in transformers v5. Most people today simply prompt a general small instruct LLM (Gemma 4, Qwen3.5, Ministral 3, Granite, SmolLM3, LFM2.5), and the practical advice in local-LLM guides is low temperature, explicit length and 'only state what is in the text' constraints, and map-reduce or refine chunking for long inputs. Purpose-tuned small models are appearing for one job at a time, for example Liquid's LFM2-2.6B-Transcript for meeting transcripts. Extractive methods (TextRank, LexRank, LSA via sumy or PyTextRank) remain the zero-GPU, zero-hallucination fallback. The open problems are faithfulness (small models still invent or drop details), 'lost in the middle' behaviour on long inputs, and the lack of any trusted way to judge summary quality. Practical guidance read in current guides and forum threads: usable context is only about 70 percent of the advertised window, chunks of roughly 20-30 pages help against lost-in-the-middle, and for multi-hour meeting audio a forum answer prefers chunk summaries merged afterwards over one huge single pass. Fresh Hub uploads tagged summarization are now mostly small LLM fine-tunes (meeting notes in French or Russian, JSON titlers) and Microsoft's MIT-licensed Aion 2.3B, rather than new seq2seq models.

## What's still missing

No small open model is purpose-trained for faithful long-document (not meeting) summarization with citations back to the source; the seq2seq specialists are all 2019-2023 and news-biased, and there is no trusted small-model summary-quality judge.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Aion 1.0 Instruct (2.3B)](#aion-10-instruct-23b) | neural-model | 1.5 GB | ≤16 GB | cpu, phone, nvidia | MIT | active |
| [BART-large-CNN](#bart-large-cnn) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | maintained |
| [compactsummary-0.5b](#compactsummary-05b) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [EnAmouur Qwen3.5-4B BetterNote v1 (French meeting notes)](#enamouur-qwen35-4b-betternote-v1-french-meeting-notes) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Gemma 3 270M and T5Gemma 2](#gemma-3-270m-and-t5gemma-2) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Gemma terms of use (gated) | maintained |
| [Gemma 3 27B-it QAT (Q4_0 / Q5_K_M)](#gemma-3-27b-it-qat-q4_0--q5_k_m) | neural-model | 19 GB | 32 GB class | nvidia, apple, amd, cpu | Gemma | active |
| [Gemma 4 12B-it (QAT q4_0)](#gemma-4-12b-it-qat-q4_0) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Gemma 4 E4B-it (and E2B-it)](#gemma-4-e4b-it-and-e2b-it) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone, browser | Apache-2.0 | active |
| [Granite 4.0 (350M, H-Micro 3B)](#granite-40-350m-h-micro-3b) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | maintained |
| [Granite 4.2 (3B, 8B)](#granite-42-3b-8b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [LFM2-2.6B-Transcript](#lfm2-26b-transcript) | neural-model | 2.7 GB | ≤16 GB | cpu, nvidia, amd, apple, npu | LFM Open License (listed as 'other' on the Hub) | active |
| [LFM2.5-1.2B-Instruct (and LFM2.5-350M / 230M)](#lfm25-12b-instruct-and-lfm25-350m--230m) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, apple, phone, npu | LFM Open License (listed as 'other' on the Hub; read the threshold terms) | active |
| [LFM3-1.7B meeting-protocol (Russian)](#lfm3-17b-meeting-protocol-russian) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia, phone | LFM Open License v1.0 ('other' on the Hub) | active |
| [Llama 3.2 (1B, 3B instruct)](#llama-32-1b-3b-instruct) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Llama 3.2 community licence (gated) | maintained |
| [LongT5 book-summary (tglobal-base-16384)](#longt5-book-summary-tglobal-base-16384) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 / BSD-3-Clause | maintained |
| [Map-reduce, refine and hierarchical summarization (method)](#map-reduce-refine-and-hierarchical-summarization-method) | classical-method | ? | ? | cpu, nvidia, apple | n/a (technique; implemented in LangChain, LlamaIndex and others) | active |
| [Ministral 3 (3B, 8B, 14B)](#ministral-3-3b-8b-14b) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [Mistral Small 3.2 24B Instruct (Q8_0)](#mistral-small-32-24b-instruct-q8_0) | neural-model | 27 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Phi-4-mini-instruct](#phi-4-mini-instruct) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [PyTextRank](#pytextrank) | library | 0.2 GB | ≤16 GB | cpu | MIT | maintained |
| [Qwen2.5-7B-Instruct-1M](#qwen25-7b-instruct-1m) | neural-model | 5 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | maintained |
| [Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)](#qwen3-30b-a3b-instruct-2507-q4_k_m) | neural-model | 20 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3-32B (Q4_K_M)](#qwen3-32b-q4_k_m) | neural-model | 22 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Qwen3-4B-Instruct-2507](#qwen3-4b-instruct-2507) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [Qwen3.5 small instruct (0.8B, 2B, 4B, 9B)](#qwen35-small-instruct-08b-2b-4b-9b) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [SmolLM3-3B](#smollm3-3b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Apache-2.0 | maintained |
| [SummLlama3 (3B / 8B)](#summllama3-3b--8b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | Llama 3 community licence (inherited from the base model; check the card) | maintained |
| [sumy](#sumy) | library | 0.1 GB | ≤16 GB | cpu, phone, mcu | Apache-2.0 | maintained |
| [textsum](#textsum) | library | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [bart-large-cnn-samsum](#bart-large-cnn-samsum) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, apple | MIT | stale |
| [BertSum / bert-extractive-summarizer](#bertsum--bert-extractive-summarizer) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [DistilBART-CNN-12-6](#distilbart-cnn-12-6) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, browser | Apache-2.0 | stale |
| [Falconsai text_summarization (T5-small)](#falconsai-text_summarization-t5-small) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, phone, browser | Apache-2.0 | stale |
| [Flan-T5 (base, large)](#flan-t5-base-large) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | superseded |
| [LED large book-summary (Longformer-Encoder-Decoder)](#led-large-book-summary-longformer-encoder-decoder) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 / BSD-3-Clause | stale |
| [MEETING_SUMMARY (BART-large fine-tune)](#meeting_summary-bart-large-fine-tune) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [mT5 multilingual XL-Sum](#mt5-multilingual-xl-sum) | neural-model | 1.3 GB | ≤16 GB | cpu, nvidia, apple | Not tagged on the Hub card; the XL-Sum data is non-commercial, so treat as non-commercial until checked | stale |
| [PEGASUS (xsum, cnn_dailymail, large)](#pegasus-xsum-cnn_dailymail-large) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | Not stated on the model card (code is Apache-2.0); confirm before commercial use | superseded |
| [pszemraj book-summary family (PEGASUS-X large, LongT5-XL)](#pszemraj-book-summary-family-pegasus-x-large-longt5-xl) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 / BSD-3-Clause | stale |

## Entries

### Aion 1.0 Instruct (2.3B)

**neural-model** · by Microsoft (Windows Applied Sciences) · 2.3B params · needs about 1.5 GB of memory (estimate) · runs on cpu, phone, nvidia · licence: MIT · released 2026-11 · active

- **What it does:** Microsoft's small on-device language model for Windows, tagged for summarization and rewriting, with a 32K context and eight languages (English, German, Spanish, Portuguese, Italian, French, Chinese, Japanese). The Hub repo is the unquantised preview; the card says a further optimised version becomes the Windows OS model in early 2027.
- **Good at:** Summarising and rewriting multi-page documents and long email threads fully on-device; MIT licence is unusually permissive for a big-vendor small model.
- **Weak at:** Needs custom code (custom_code, new 'aion' architecture), so stock llama.cpp and Ollama builds may not run it until architecture support lands; the card makes no claim for other tasks and asks for evaluation before high-risk use.
- **What people say:** Brand new, so little practitioner discussion yet. The repo's own discussions show third parties already posting LiteRT-LM int8 (Android/iOS, GPU path needs about 8 GB RAM) and GGUF Q4_0 builds, a Rust 'cortiq' build, and a request for Polish support.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B) · [Repo](https://github.com/microsoft/Aion-Instruct-Preview-Sample)
- **Discussion:** [1](https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B/discussions/3) · [2](https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B/discussions/1)
- **Popularity:** 48 GitHub stars · 168 Hugging Face likes · 9,952 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model was primarily trained for general-purpose text scenarios including document comprehension, content analysis, question answering, and natural language understanding.” “With context window extending to 32K tokens, it can process multi-page documents, lengthy email threads, and complex technical specifications entirely on-device, ensuring user data remains private.” [source](https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B)

### BART-large-CNN

**neural-model** · by Facebook / Meta · 406M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2020 · maintained

- **What it does:** Encoder-decoder model fine-tuned on CNN/DailyMail news; the long-time default 'summarization' checkpoint.
- **Good at:** Fast, cheap news-style abstractive summaries on CPU with no prompt engineering.
- **Weak at:** Inputs capped around 1024 tokens (about 800 words); trained on news so it over-copies lead sentences and can state wrong facts.
- **What people say:** A model-card thread asks the maximum input length and gets the community answer of 1024 tokens, roughly 800 words. Another thread recommends it over PEGASUS-XSum for accuracy.
- **Links:** [Hugging Face](https://huggingface.co/facebook/bart-large-cnn)
- **Discussion:** [1](https://huggingface.co/facebook/bart-large-cnn/discussions/95) · [2](https://huggingface.co/google/pegasus-xsum/discussions/16)
- **Popularity:** 1,653 Hugging Face likes · 1,014,389 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “BART is particularly effective when fine-tuned for text generation (e.g. summarization, translation) but also works well for comprehension tasks (e.g. text classification, question answering).” “This particular checkpoint has been fine-tuned on CNN Daily Mail, a large collection of text-summary pairs.” “You can use this model for text summarization.” [source](https://huggingface.co/facebook/bart-large-cnn)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44094933) · [2](https://news.ycombinator.com/item?id=38253660)

### compactsummary-0.5b

**neural-model** · by vennyvirtuoso (community) · 0.5B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A Qwen2.5-0.5B-Instruct fine-tune that returns strict JSON with a one-sentence summary, a short title and key entities; GGUF quants from 0.4 GB are on the Hub.
- **Good at:** Very small, fast, structured output for titling chats or tagging documents on CPU or phone.
- **Weak at:** One-sentence summaries only; the author evaluates on their own data and a 0.5B model will drop detail on long inputs.
- **Research note (no link, unverified):** Almost no usage yet (new upload with near-zero downloads for the original and a few hundred for the GGUF); the only performance claim is the author's own latency figure of about 355 ms per document.
- **Links:** [Hugging Face](https://huggingface.co/vennyvirtuoso/compactsummary-0.5b)
- **Family** (as declared on Hugging Face): adapter on [Qwen2.5-0.5B-Instruct](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen25-05b-instruct)
- **Popularity:** licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Single-sentence executive briefing generation for incoming emails, notifications, and customer transcripts.” [source](https://huggingface.co/vennyvirtuoso/compactsummary-0.5b)

### EnAmouur Qwen3.5-4B BetterNote v1 (French meeting notes)

**neural-model** · by EnAmouur (community) · 4B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A LoRA fine-tune of Qwen3.5-4B, merged and quantised to Q4_K_M (2.58 GB), that turns French meeting or lecture transcripts into a summary, action items, decisions, open questions and a glossary; built for a local transcribe-and-summarise app.
- **Good at:** French meetings and lectures entirely offline; structured notes sections instead of one blob of prose.
- **Weak at:** French only, trained on synthetic data and not for general chat; the author's numbers come from their own test set.
- **Research note (no link, unverified):** Author reports it cut invented glossary terms sharply versus the general model it replaced.
- **Links:** [Hugging Face](https://huggingface.co/EnAmouur/Qwen3.5-4B-BetterNote-v1-GGUF)
- **Family** (as declared on Hugging Face): adapter on [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Popularity:** 1 Hugging Face likes · 567 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Built for meetings and lectures, not general chat.” [source](https://huggingface.co/EnAmouur/Qwen3.5-4B-BetterNote-v1-GGUF)

### Gemma 3 270M and T5Gemma 2

**neural-model** · by Google · 0.27B (Gemma 3); 0.27B to 4B per side (T5Gemma 2) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Gemma terms of use (gated) · released 2025-07 · maintained

- **What it does:** Gemma 3 270M is a tiny decoder meant to be fine-tuned for one job (LiteRT and ONNX builds exist); T5Gemma 2 is the encoder-decoder Gemma line for seq2seq tasks like summarisation and editing.
- **Good at:** A good starting point for a narrow, fine-tuned summariser or titler that must run on a phone or in a browser.
- **Weak at:** Out of the box too small for open-ended summarisation; both are gated under Gemma terms rather than a plain open licence.
- **Research note (no link, unverified):** The 270M instruct model has over 700 likes on the Hub and community ONNX, GGUF and LiteRT conversions, showing it is mainly used as a fine-tuning base.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3-270m-it) · [Home](https://huggingface.co/google/t5gemma-2-1b-1b)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 3 270M](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#gemma-3-270m); others here built on it: [FoodExtract Gemma-3-270M](../long-tail-domains/ingredient-parsing.md#foodextract-gemma-3-270m), [git-diff-to-commit (Gemma 3 270M)](../mid-size-single-job-llms/commit-message-and-pr-review-models.md#git-diff-to-commit-gemma-3-270m)
- **Popularity:** 743 Hugging Face likes · 29,902 recent downloads · licence on record: gemma

### Gemma 3 27B-it QAT (Q4_0 / Q5_K_M)

**neural-model** · by Google · 27B params · needs about 19 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Gemma · released 2025-03 · active

- **What it does:** Multimodal Gemma with image input; QAT build keeps quality at 4-bit.
- **Good at:** Multilingual page reading and summarising scanned documents.
- **Weak at:** Not tuned for OCR bounding boxes or strict layout output.
- **What people say:** One commenter uses this quantised build for README generation and likes it. In an MLX speed comparison on Apple silicon it ran noticeably slower than the other models listed.
- **Links:** [Hugging Face](https://huggingface.co/bartowski/google_gemma-3-27b-it-qat-GGUF)
- **Family** (as declared on Hugging Face): quantized from [google/gemma-3-27b-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-3-27b-it-qat-q4_0-unquantized)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45778011) · [2](https://news.ycombinator.com/item?id=45775449)
- **Popularity:** 37 Hugging Face likes · 29,980 recent downloads · licence on record: gemma

### Gemma 4 12B-it (QAT q4_0)

**neural-model** · by Google · 12B params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** The mid-size Gemma 4 that still fits a 16 GB machine when run from Google's quantization-aware q4_0 GGUF or w4a16 builds.
- **Good at:** Higher-quality abstractive summaries and structured outputs (bullets, templates) than the 2B-4B class, with room left for a long context.
- **Weak at:** Needs a real GPU or a recent Apple chip for comfortable speed; KV cache for very long inputs adds several GB on top of the weights.
- **What people say:** A 2026 local-LLM guide names Gemma 3 12B at Q5 as its pick for a 16 GB card and single-pass long documents.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf)
- **Family** (as declared on Hugging Face): quantized from [google/gemma-4-12B-it-qat-q4_0-unquantized](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized)
- **Discussion:** [1](https://llmconfigurator.com/en/best-local-llm/summarization)
- **Popularity:** 436 Hugging Face likes · 1,195,615 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49912533)

### Gemma 4 E4B-it (and E2B-it)

**neural-model** · by Google · 4.5B effective (8B with embeddings); E2B smaller params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone, browser · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** General small instruct model with 128K context and text, image and audio input; the 'E' sizes are built for laptops and phones. Google also ships quantization-aware (QAT) q4_0 GGUF builds that keep quality at roughly 4-bit size.
- **Good at:** Prompted summaries of articles, transcripts and documents in many languages on modest hardware; long context lets short documents go in one pass.
- **Weak at:** Not summarization-specific, so length control and faithfulness depend on the prompt; very long transcripts still need chunking.
- **What people say:** Commenters on a small-model thread treat Gemma 4 E2B as the bar that other tiny models fail to clear.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E4B-it) · [Home](https://huggingface.co/google/gemma-4-E4B-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-E4B](https://huggingface.co/google/gemma-4-E4B); others here built on it: [OpenVINO model hub on Hugging Face (LLMs, Whisper, Kokoro, rerankers as -ov repos)](../ecosystems-hubs-catalogs/intel-geti-and-openvino-open-model-zoo.md#openvino-model-hub-on-hugging-face-llms-whisper-kokoro-rerankers-as--ov-repos), [Gemma-4-E4B Godot (bekoozkan)](../mid-size-single-job-llms/engine-verified-language-coders.md#gemma-4-e4b-godot-bekoozkan), [HeliosLM HDL E4B](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#helioslm-hdl-e4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49173107)
- **Popularity:** 1,984 Hugging Face likes · 3,782,915 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49744970) · [2](https://news.ycombinator.com/item?id=49267925)

### Granite 4.0 (350M, H-Micro 3B)

**neural-model** · by IBM · 0.35B-3B params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** IBM's earlier Granite 4.0 small line: a 350M model for very constrained devices and a 3B hybrid (Mamba plus attention) H-Micro model.
- **Good at:** Tiny footprint and long-context efficiency from the hybrid design.
- **Weak at:** The 350M size is too small for dependable summaries.
- **What people say:** A mirrored r/LocalLLaMA post testing a 6 GB GPU reports Granite 4 350M hallucinating when summarising, while a 0.8B Qwen3.5 model was usable but slow.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-4.0-350m)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-4.0-350m-base](https://huggingface.co/ibm-granite/granite-4.0-350m-base); others here built on it: [Granite Docling V2 (500M and 2B)](../documents-text/document-ocr-and-parsing-small-vlms.md#granite-docling-v2-500m-and-2b)
- **Discussion:** [1](https://prismix.dev/news/1eb13c18bb10)
- **Popularity:** 77 Hugging Face likes · 22,685 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48709078)

### Granite 4.2 (3B, 8B)

**neural-model** · by IBM · 3.7B / 8B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** IBM's enterprise-oriented small instruct models with thinking and tool-calling modes and GGUF builds.
- **Good at:** Document-style tasks and structured output in a business setting, with a clean Apache licence.
- **Weak at:** Not tuned for summarization specifically; thinking mode adds tokens you rarely want for a plain digest.
- **What people say:** Commenters describe Granite 4.2 as a small model tuned for agentic work that runs in about 5 GB of memory, and some argue for choosing the right model for each job. Skeptics point to a listing where the 8B got 14 of 22 questions right on consumer hardware and call that unreliable, and one user found the 30B reasoning variant wordy and corporate-sounding when it was wrong.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-4.2-3b)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-4.1-3b-base](https://huggingface.co/ibm-granite/granite-4.1-3b-base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50265503) · [2](https://news.ycombinator.com/item?id=49533247) · [3](https://news.ycombinator.com/item?id=49444893) · [4](https://news.ycombinator.com/item?id=50246781)
- **Popularity:** 143 Hugging Face likes · 42,275 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Granite 4.2 generation introduces native reasoning (thinking) capabilities, allowing models to perform step-by-step chain-of-thought reasoning before producing final answers.” [source](https://huggingface.co/ibm-granite/granite-4.2-3b)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50265130)

### LFM2-2.6B-Transcript

**neural-model** · by Liquid AI (with AMD) · 2.6B params · needs about 2.7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, npu · licence: LFM Open License (listed as 'other' on the Hub) · released 2025-12 · active

- **What it does:** Purpose-tuned for private on-device meeting summaries: executive summary, detailed summary, action items, key decisions, participants and topics from a speaker-labelled transcript. Ships as GGUF, ONNX and MLX; Liquid says a roughly 60-minute transcript fits in about 2.7 GB of RAM.
- **Good at:** 30-60 minute English meeting transcripts in a fixed input format, producing structured sections at low temperature (0.3 recommended).
- **Weak at:** English only, single-turn, tied to one input layout; quality claims come from the vendor on synthetic transcripts, not independent tests.
- **What people say:** Coverage so far is mostly vendor and press material (Liquid and AMD announced it for on-device meeting summaries); independent reports on real meetings were not found. On the general LFM2.5 line, HN opinion is split on how well Liquid's small models hold up in practice.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2-2.6B-Transcript) · [Home](https://docs.liquid.ai/lfm/models/lfm2-2.6b-transcript)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2-2.6B](https://huggingface.co/LiquidAI/LFM2-2.6B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49173107)
- **Popularity:** 165 Hugging Face likes · 525 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “Based on LFM2-2.6B, LFM2-2.6B-Transcript is designed for private, on-device meeting summarization.” [source](https://huggingface.co/LiquidAI/LFM2-2.6B-Transcript)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Capabilities: The model is trained for long-form transcript summarization (30-60 minute meetings), producing clear, structured outputs including key points, decisions, and action items with consistent tone and formatting.” [source](https://huggingface.co/LiquidAI/LFM2-2.6B-Transcript)

### LFM2.5-1.2B-Instruct (and LFM2.5-350M / 230M)

**neural-model** · by Liquid AI · 230M-2.6B params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, npu · licence: LFM Open License (listed as 'other' on the Hub; read the threshold terms) · released 2026-01 · active

- **What it does:** Non-transformer hybrid models designed for fast CPU and phone inference, down to 230M parameters, with GGUF builds.
- **Good at:** Very small footprint and fast prefill for short-document summaries and extraction on laptops, phones and NPUs.
- **Weak at:** Tiny sizes drift from the source on long or nuanced documents; the licence is custom, not Apache or MIT.
- **What people say:** Opinions split: one commenter says Liquid models 'never worked well' for them in practice, another says Liquid trains for reliable tiny-model behaviour that other families do not attempt. Another reports running the 2.6B at 25-30 tokens/s on an old GPU.
- **Links:** [Hugging Face](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2.5-1.2B-Base](https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base); superseded by [LFM3 family (1.7B, VL-2B, Audio-2B, Omni-2B)](../ecosystems-hubs-catalogs/ollama-library.md#lfm3-family-17b-vl-2b-audio-2b-omni-2b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49173107)
- **Popularity:** 671 Hugging Face likes · 57,676 recent downloads · licence on record: other
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48545654) · [2](https://news.ycombinator.com/item?id=46685081)

### LFM3-1.7B meeting-protocol (Russian)

**neural-model** · by Den4ikAI (community, base by Liquid AI) · 1.7B params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia, phone · licence: LFM Open License v1.0 ('other' on the Hub) · released 2026-11 · active

- **What it does:** LoRA fine-tune of Liquid LFM3-1.7B that converts a Russian conversation transcript into a meeting protocol (topic, summary, decisions, tasks with owner and deadline, key facts) as strict JSON; Q4_K_M GGUF is 1.1 GB.
- **Good at:** Russian-language meeting minutes on a phone or CPU laptop with no internet.
- **Weak at:** Russian only; the author validated on a very small sample (a dozen examples).
- **Research note (no link, unverified):** The author reports about 100 tokens/s prompt reading and about 13 tokens/s generation on a 4-core AVX2 x86 CPU, and a memory peak near 1.3 GB with one runtime flag.
- **Links:** [Hugging Face](https://huggingface.co/Den4ikAI/LFM3-1.7B-meeting-protocol-ru-GGUF)
- **Family** (as declared on Hugging Face): quantized from [LFM3 family (1.7B, VL-2B, Audio-2B, Omni-2B)](../ecosystems-hubs-catalogs/ollama-library.md#lfm3-family-17b-vl-2b-audio-2b-omni-2b)
- **Popularity:** 2 Hugging Face likes · 422 recent downloads · licence on record: other

### Llama 3.2 (1B, 3B instruct)

**neural-model** · by Meta · 1B-3B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Llama 3.2 community licence (gated) · released 2024-09 · maintained

- **What it does:** Meta's small text models, still a standard 'safe default' for small-model summarisation and for fine-tuning.
- **Good at:** Short and medium summaries, broad tooling support (llama.cpp, ExecuTorch, MLX, Ollama).
- **Weak at:** Older than Gemma 4, Qwen3.5 and Granite 4; gated download and a custom licence with use restrictions.
- **What people say:** Recommended together with Qwen 2.5 as the safe small choices in a Hugging Face forum thread on meeting summaries and action items.
- **Links:** [Hugging Face](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- **Discussion:** [1](https://discuss.huggingface.co/t/transcription-summaries-and-actions/144096)
- **Popularity:** 3,142 Hugging Face likes · 607,488 recent downloads · licence on record: llama3.2
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49825362)

### LongT5 book-summary (tglobal-base-16384)

**neural-model** · by pszemraj (community) · 248M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 / BSD-3-Clause · released 2022 · maintained

- **What it does:** Google's LongT5 fine-tuned on BookSum to produce 'SparkNotes-style' summaries of up to 16,384 input tokens; the author also publishes the textsum package and ONNX builds.
- **Good at:** Single-pass summaries of long articles, papers and narrative text on a CPU or small GPU.
- **Weak at:** Author warns summaries are not foolproof; needs an old transformers version (4.22) per its notice; summarization pipeline not supported in transformers v5.
- **Research note (no link, unverified):** Very widely downloaded and the author says it generalises reasonably to academic and narrative text; for 30k+ token inputs he suggests splitting into batches.
- **Links:** [Hugging Face](https://huggingface.co/pszemraj/long-t5-tglobal-base-16384-book-summary) · [Paper](https://arxiv.org/abs/2112.07916)
- **Popularity:** 136 Hugging Face likes · 479 recent downloads · licence on record: apache-2.0

### Map-reduce, refine and hierarchical summarization (method)

**classical-method** · by community · memory need unknown · runs on cpu, nvidia, apple · licence: n/a (technique; implemented in LangChain, LlamaIndex and others) · released 2023 · active

- **What it does:** Splits a long document into chunks, summarizes each (map), then summarizes the summaries (reduce); 'refine' updates a running summary chunk by chunk; hierarchical repeats the reduce over sections.
- **Good at:** Lets any small model handle very long inputs; chunks can run in parallel.
- **Weak at:** Cross-section connections get lost in map-reduce; refine forgets early material and cannot be parallelised.
- **What people say:** A local-LLM guide describes exactly these trade-offs and lists hallucinated details, lost-in-the-middle and over-compression as the common failure modes.
- **Discussion:** [1](https://insiderllm.com/guides/best-local-llms-summarization/)

### Ministral 3 (3B, 8B, 14B)

**neural-model** · by Mistral AI · 3B-14B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** Mistral's small dense instruct models, with GGUF builds and a WebGPU demo for the 3B; 14B is borderline for 16 GB.
- **Good at:** Multilingual summaries (European languages, Chinese, Japanese, Arabic) in a small footprint.
- **Weak at:** No summarization-specific tuning; quality at 3B follows the usual small-model limits on long inputs.
- **What people say:** Users who run Ministral 3 locally are mostly positive: one has summarized hundreds of documents with the 8B and calls it a boon for smaller use cases, another uses the 3B as a fast daily driver (about 70 tok/s on a GPU) for coding lookups, and a third says the 14B Reasoning variant punches above its weight for prototypes. The 14B follows length constraints like "5 bullet points" reasonably well, though it sometimes misses exact syllable counts. One commenter does call Ministral 3 a boring, flop-like release compared with older Mistral models such as Nemo.
- **Links:** [Hugging Face](https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512)
- **Family** (as declared on Hugging Face): quantized from [mistralai/Ministral-3-3B-Base-2512](https://huggingface.co/mistralai/Ministral-3-3B-Base-2512); others here built on it: [Nemotron-3-Embed-1B](../retrieval-embeddings/text-embeddings.md#nemotron-3-embed-1b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48647304) · [2](https://news.ycombinator.com/item?id=48174686) · [3](https://news.ycombinator.com/item?id=48171876) · [4](https://news.ycombinator.com/item?id=48853510) · [5](https://news.ycombinator.com/item?id=49607711) · [6](https://news.ycombinator.com/item?id=48237809)
- **Popularity:** 305 Hugging Face likes · 85,720 recent downloads · licence on record: apache-2.0

### Mistral Small 3.2 24B Instruct (Q8_0)

**neural-model** · by Mistral AI · 24B params · needs about 27 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** 24B vision-capable instruct model; Q8_0 is 25.1 GB, Q5_K_M 16.8 GB fits a 24 GB card with long context.
- **Good at:** Clean JSON/function-call output, document Q&A, summarisation.
- **Weak at:** Q8 leaves almost no context room on 32 GB.
- **What people say:** One commenter building a streaming voice pipeline says they use this model as the LLM and that it works well for their use case. Another comment says it works well as the LLM after switching from Nemotron 3.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Mistral-Small-3.2-24B-Instruct-2506-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Mistral Small 3.2 24B Instruct (vision)](../mid-size-single-job-llms/mid-size-vision-language-models.md#mistral-small-32-24b-instruct-vision)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46752256) · [2](https://news.ycombinator.com/item?id=46742667)
- **Popularity:** 201 Hugging Face likes · 87,583 recent downloads · licence on record: apache-2.0

### Phi-4-mini-instruct

**neural-model** · by Microsoft · 3.8B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2025-02 · maintained

- **What it does:** Compact MIT-licensed instruct model aimed at reasoning and instruction following.
- **Good at:** Short-document summaries and extraction on CPU or small GPUs.
- **Weak at:** Older than the 2026 families; weaker on multilingual input.
- **What people say:** Several threads report load failures tied to the rope scaling config, including a ValueError in Hugging Face Inference Endpoints, and one reports a similar error in llama.cpp. Others report an ImportError for LossKwargs with some transformers versions, and a SageMaker TGI deployment failing its health check.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/Phi-4-mini-instruct)
- **Discussion:** [1](https://huggingface.co/microsoft/Phi-4-mini-instruct/discussions/1) · [2](https://huggingface.co/microsoft/Phi-4-mini-instruct/discussions/22) · [3](https://huggingface.co/microsoft/Phi-4-mini-instruct/discussions/39) · [4](https://huggingface.co/microsoft/Phi-4-mini-instruct/discussions/30)
- **Popularity:** 889 Hugging Face likes · 300,316 recent downloads · licence on record: mit

### PyTextRank

**library** · by DerwenAI · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016 · maintained

- **What it does:** spaCy pipeline component implementing TextRank for key-phrase extraction and lightweight extractive summaries.
- **Good at:** Key phrases plus ranked sentences inside an existing spaCy pipeline, with no GPU.
- **Weak at:** Extractive only; quality depends on the language model in spaCy.
- **What people say:** Users report overlapping or nested keyphrases, since the output draws on spaCy noun chunks and entities, and a NotImplementedError for Russian because spaCy has no noun-chunk iterator for that language. Early users also hit a KeyError on the example file and import errors.
- **Links:** [Repo](https://github.com/DerwenAI/pytextrank)
- **Discussion:** [1](https://github.com/DerwenAI/pytextrank/issues/193) · [2](https://github.com/DerwenAI/pytextrank/issues/204) · [3](https://github.com/DerwenAI/pytextrank/issues/47) · [4](https://github.com/DerwenAI/pytextrank/issues/42)
- **Popularity:** 2,216 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=12634010)

### Qwen2.5-7B-Instruct-1M

**neural-model** · by Alibaba Qwen · 7.6B params · needs about 5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** Qwen2.5 7B variant with a very long (1M token) context window, aimed at single-pass summaries of long documents and transcripts.
- **Good at:** Whole-document or multi-hour transcript summaries without chunking, when you have the memory for the KV cache.
- **Weak at:** KV cache, not weights, becomes the limit in 16 GB; long single-pass summaries are slow and still suffer from lost-in-the-middle effects.
- **What people say:** Suggested by a forum answer to someone summarising 1-6 hour Whisper-plus-diarisation transcripts, alongside the advice that chunking and merging intermediate summaries is the more practical route.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-7B](https://huggingface.co/Qwen/Qwen2.5-7B)
- **Discussion:** [1](https://discuss.huggingface.co/t/transcription-summaries-and-actions/144096)
- **Popularity:** 382 Hugging Face likes · 31,988 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “You can also use the previous framework that supports Qwen2.5 for inference, but accuracy degradation may occur for sequences exceeding 262,144 tokens.” [source](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M)

### Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)

**neural-model** · by Alibaba Qwen · 30B (3B active) params · needs about 20 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** MoE general model; fast on Macs and 24 GB GPUs.
- **Good at:** Summarisation, schema extraction, query rewriting at speed.
- **Weak at:** Weaker reasoning than dense 32B.
- **What people say:** Commenters report it runs fast on consumer hardware, including a 24 GB GPU and a 16 GB mini PC at reduced quantisation. Quality reports are mixed: one found the Q4 quant not great for coding, while another says it is fast enough for coding work and a third finds a Q3 quant surprisingly sharp.
- **Links:** [Hugging Face](https://huggingface.co/unsloth/Qwen3-30B-A3B-Instruct-2507-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-30B-A3B-Instruct-2507 (Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#qwen3-30b-a3b-instruct-2507-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48566516) · [2](https://news.ycombinator.com/item?id=47370701) · [3](https://news.ycombinator.com/item?id=46537097) · [4](https://news.ycombinator.com/item?id=46526698) · [5](https://news.ycombinator.com/item?id=46522661)
- **Popularity:** 327 Hugging Face likes · 250,136 recent downloads · licence on record: apache-2.0

### Qwen3-32B (Q4_K_M)

**neural-model** · by Alibaba Qwen · 32B params · needs about 22 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-04 · active

- **What it does:** Dense general model with thinking mode, usable for summarisation, extraction and rewriting.
- **Good at:** Long document summaries, JSON extraction.
- **Weak at:** Dense 32B is slower than the A3B MoE.
- **What people say:** One thread asks whether vLLM can load Qwen3 GGUF files and reports a validation error that the GGUF architecture is not supported in that vLLM version. The thread has no confirmed fix.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-32B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Qwen3-32B](../general-purpose-local-llms/general-purpose-32-gb-class-llms-20-36b-quantized-to-fit-24-28-gb.md#qwen3-32b)
- **Discussion:** [1](https://huggingface.co/Qwen/Qwen3-32B-GGUF/discussions/3)
- **Popularity:** 80 Hugging Face likes · 123,282 recent downloads · licence on record: apache-2.0

### Qwen3-4B-Instruct-2507

**neural-model** · by Alibaba Qwen · 4B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** Non-thinking 4B instruct model with long context; a very common default for a local summariser on 6-8 GB cards.
- **Good at:** Following length and format instructions, summarising long transcripts and articles in many languages.
- **Weak at:** Small-model faithfulness limits: can drop or blur details at long context, so check numbers against the source.
- **What people say:** Local-LLM guides pair the Qwen3 family with meeting transcripts on 8-12 GB cards and advise low temperature and a "state only what is in the text" instruction.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- **Family** (as declared on Hugging Face): others here built on it: [CE-RM-4B](../agents-safety/judges-and-reward-models.md#ce-rm-4b), [Molmo2 (4B / 8B)](../vision/video-question-answering-small-video-llms.md#molmo2-4b--8b), [CyberSecQwen-4B](../security-ops/security-domain-and-offensive-security-llms.md#cybersecqwen-4b), [Plano and Plano-Orchestrator (4B)](../agents-safety/model-routers.md#plano-and-plano-orchestrator-4b), [recipe-lens-4b](../long-tail-domains/recipe-generation.md#recipe-lens-4b), [TCAndon-Router](../agents-safety/model-routers.md#tcandon-router)
- **Discussion:** [1](https://insiderllm.com/guides/best-local-llms-summarization/)
- **Popularity:** 1,056 Hugging Face likes · 17,200,741 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49918498) · [2](https://news.ycombinator.com/item?id=44816148) · [3](https://news.ycombinator.com/item?id=48518769) · [4](https://news.ycombinator.com/item?id=47295692)

### Qwen3.5 small instruct (0.8B, 2B, 4B, 9B)

**neural-model** · by Alibaba Qwen · 0.8B-9B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-02 · active

- **What it does:** A ladder of Apache-licensed multimodal instruct models; the 4B and 9B are the usual picks for local summarization and the 0.8B runs on phones.
- **Good at:** Following length and format instructions, multilingual summaries, and meeting-transcript digests when chunked.
- **Weak at:** Sub-2B sizes drift from the source and drop details; reasoning/thinking mode can pad or restructure a summary unless switched off.
- **What people say:** In a small-model thread a commenter says LFM2.5 2.6B is not competitive with the 2x-larger Qwen 4B and asks why Qwen3.5 2B was left out of the comparison. Local-guide writers recommend the Qwen line for length control.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3.5-4B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base); others here built on it: [Qwen3.5-4B-SFT-decompiler-O0 (community fine-tune)](../security-ops/neural-decompilation.md#qwen35-4b-sft-decompiler-o0-community-fine-tune), [EnAmouur Qwen3.5-4B BetterNote v1 (French meeting notes)](../documents-text/summarization.md#enamouur-qwen35-4b-betternote-v1-french-meeting-notes), [qwen3.5-4b-memory-v2 (ZeroMem)](../agents-safety/memory-extraction-and-query-expansion.md#qwen35-4b-memory-v2-zeromem), [chart2table-qwen3.5-4b-v1](../documents-text/chart-and-figure-to-data-table.md#chart2table-qwen35-4b-v1), [Transliteration 2.0 (UnimeType)](../documents-text/transliteration-romanisation-and-diacritic-restoration.md#transliteration-20-unimetype), [DR-Tulu2-4B](../agents-safety/memory-extraction-and-query-expansion.md#dr-tulu2-4b) and 15 more
- **Discussion:** [1](https://news.ycombinator.com/item?id=49173107) · [2](https://insiderllm.com/guides/best-local-llms-summarization/)
- **Popularity:** 1,276 Hugging Face likes · 3,014,678 recent downloads · licence on record: apache-2.0

### SmolLM3-3B

**neural-model** · by Hugging Face · 3B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** Fully open 3B model (weights, data recipes and checkpoints) with an ONNX build for browsers and edge devices.
- **Good at:** Transparent, hackable base for fine-tuning your own summarizer.
- **Weak at:** Overtaken in raw quality by newer 2026 models of similar size.
- **What people say:** Practitioners mostly report on getting it running and tuning it rather than on summarization quality. Early adopters hit chat template and runtime-support gaps in llama.cpp and Ollama, which were patched, and MLX-LM offered an alternative path. People also fine-tuned it with LoRA on Blackwell hardware and showed a demo on an iPhone with speech recognition and text-to-speech, which one commenter took as a sign that on-device use is viable.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceTB/SmolLM3-3B)
- **Family** (as declared on Hugging Face): fine-tuned from [HuggingFaceTB/SmolLM3-3B-Base](https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44507822) · [2](https://news.ycombinator.com/item?id=44504715) · [3](https://news.ycombinator.com/item?id=46351354) · [4](https://news.ycombinator.com/item?id=45201174)
- **Popularity:** 1,086 Hugging Face likes · 142,179 recent downloads · licence on record: apache-2.0

### SummLlama3 (3B / 8B)

**neural-model** · by DISLab · 3B / 8B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Llama 3 community licence (inherited from the base model; check the card) · released 2024-11 · maintained

- **What it does:** Llama 3 / 3.1 / 3.2 instruct models further trained with preference optimisation specifically on summaries judged for faithfulness, completeness and conciseness; community GGUF quantisations exist.
- **Good at:** Summaries that stick closer to the source than the stock Llama instruct models it was tuned from.
- **Weak at:** Llama-3-era base; newer Gemma/Qwen generations are stronger general models.
- **Research note (no link, unverified):** It mostly appears as GGUF quant uploads.
- **Links:** [Hugging Face](https://huggingface.co/DISLab/SummLlama3-8B) · [Paper](https://arxiv.org/abs/2410.13116)
- **Family** (as declared on Hugging Face): fine-tuned from [meta-llama/Meta-Llama-3-8B-Instruct](https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct)
- **Popularity:** 16 Hugging Face likes · 52 recent downloads

### sumy

**library** · by community (miso-belica) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, mcu · licence: Apache-2.0 · released 2013 · maintained

- **What it does:** Pure-Python extractive summarization toolkit with LSA, LexRank, Luhn, Edmundson, TextRank, KL-sum and others, a CLI, and HTML-page input.
- **Good at:** No model, no GPU, deterministic, never invents text; fine for quick digests and as a sanity baseline.
- **Weak at:** Picks existing sentences only, so output can read choppily and misses cross-sentence synthesis.
- **What people say:** One user reported a TypeError when setting English as the language on Python 2.7, traced to the German stemmer.
- **Links:** [Repo](https://github.com/miso-belica/sumy)
- **Discussion:** [1](https://github.com/miso-belica/sumy/issues/13)
- **Popularity:** 3,698 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Sumy contains command line utility for quick summarization of documents.” [source](https://github.com/miso-belica/sumy)
- **Discussions that name it:** [1](https://github.com/miso-belica/sumy/pull/169) · [2](https://github.com/miso-belica/sumy/pull/100) · [3](https://github.com/miso-belica/sumy/pull/117)

### textsum

**library** · by pszemraj (community) · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023 · maintained

- **What it does:** CLI and Python API that batches and chunks long text files through a transformers summarizer (for example LongT5) and stitches the pieces together.
- **Good at:** Summarizing text files of any length with a local seq2seq model without writing chunking code.
- **Weak at:** Tied to transformers seq2seq models, which are frozen at 2022-era quality.
- **Research note (no link, unverified):** Recommended by the LongT5 book-summary author as the simpler route for long documents.
- **Links:** [Repo](https://github.com/pszemraj/textsum)
- **Popularity:** 133 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/pszemraj/textsum/issues/14) · [2](https://github.com/pszemraj/textsum/pull/8)

### bart-large-cnn-samsum

**neural-model** · by philschmid (community) · 406M params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2022 · stale

- **What it does:** BART-large-CNN further tuned on the SAMSum chat-summary dataset; a standard example in Hugging Face and SageMaker tutorials.
- **Good at:** Messenger-style conversation summaries.
- **Weak at:** Short chat only; not meant for long documents.
- **What people say:** Users report a truncated final sentence when a max length is set, and an 'index out of range' error on large inputs. Others ask how to load the model offline behind a firewall, which a reply answers by saving the repository to a local directory.
- **Links:** [Hugging Face](https://huggingface.co/philschmid/bart-large-cnn-samsum)
- **Discussion:** [1](https://huggingface.co/philschmid/bart-large-cnn-samsum/discussions/8) · [2](https://huggingface.co/philschmid/bart-large-cnn-samsum/discussions/12) · [3](https://huggingface.co/philschmid/bart-large-cnn-samsum/discussions/5)
- **Popularity:** 268 Hugging Face likes · 44,574 recent downloads · licence on record: mit

### BertSum / bert-extractive-summarizer

**neural-model** · by nlpyang; dmmiller612 · 110M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · stale

- **What it does:** BERT-based extractive summarizers (PreSumm for training, bert-extractive-summarizer as an easy wrapper that clusters sentence embeddings).
- **Good at:** Embedding-aware sentence selection that keeps source wording.
- **Weak at:** Both repos have had no meaningful updates since 2023-2024; small LLMs have taken over.
- **What people say:** One commenter says a publisher's team integrated BertSum into an internal summarisation library and described it as state of the art at the time.
- **Links:** [Repo](https://github.com/dmmiller612/bert-extractive-summarizer)
- **Discussion:** [1](https://news.ycombinator.com/item?id=22256256)
- **Popularity:** 1,451 GitHub stars · licence on record: MIT

### DistilBART-CNN-12-6

**neural-model** · by sshleifer (Hugging Face) · 306M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: Apache-2.0 · released 2020 · stale

- **What it does:** Distilled, faster BART fine-tuned on CNN/DailyMail; there is also a Transformers.js build for in-browser use.
- **Good at:** Lower latency than BART-large on CPU with similar news-style output.
- **Weak at:** Same news bias and length cap as BART; no updates since 2021.
- **Research note (no link, unverified):** Its high download count suggests it lives on in older tutorials and pipelines.
- **Links:** [Hugging Face](https://huggingface.co/sshleifer/distilbart-cnn-12-6)
- **Popularity:** 331 Hugging Face likes · 192,985 recent downloads · licence on record: apache-2.0

### Falconsai text_summarization (T5-small)

**neural-model** · by Falcons.ai · 60M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: Apache-2.0 · released 2023 · stale

- **What it does:** T5-small fine-tuned for summarization; one of the smallest ready-made summarizers.
- **Good at:** Near-instant CPU or in-browser summaries of short texts.
- **Weak at:** Short, generic output with limited faithfulness on anything nuanced.
- **Research note (no link, unverified):** Popular on the Hub by likes for a tiny model.
- **Links:** [Hugging Face](https://huggingface.co/Falconsai/text_summarization)
- **Family** (as declared on Hugging Face): others here built on it: [very-small-prompt-compression](../documents-text/prompt-compression-and-context-pruning.md#very-small-prompt-compression)
- **Popularity:** 323 Hugging Face likes · 4,344 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Fine-Tuned T5 Small is a variant of the T5 transformer model, designed for the task of text summarization.” [source](https://huggingface.co/Falconsai/text_summarization)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Text Summarization: The primary intended use of this model is to generate concise and coherent text summaries.” “It is well-suited for applications that involve summarizing lengthy documents, news articles, and textual content.” [source](https://huggingface.co/Falconsai/text_summarization)

### Flan-T5 (base, large)

**neural-model** · by Google · 248M / 783M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2022 · superseded

- **What it does:** Instruction-tuned T5 that follows a 'Summarize:' prompt; the small sizes were the first widely used local prompt-driven summarizers.
- **Good at:** Tiny, CPU-friendly instruction following and a good base for fine-tuning your own summarizer.
- **Weak at:** Short context and weak long-form fluency compared with current 1-4B LLMs.
- **Research note (no link, unverified):** Still among the most downloaded text2text models; mostly used today as a fine-tuning base or in legacy pipelines.
- **Links:** [Hugging Face](https://huggingface.co/google/flan-t5-large) · [Paper](https://arxiv.org/abs/2210.11416)
- **Popularity:** 896 Hugging Face likes · 310,012 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Flan-T5 should not be used directly in any application, without a prior assessment of safety and fairness concerns specific to the application.” [source](https://huggingface.co/google/flan-t5-large)

### LED large book-summary (Longformer-Encoder-Decoder)

**neural-model** · by pszemraj / AllenAI · 460M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 / BSD-3-Clause · released 2022 · stale

- **What it does:** AllenAI's 16K-token LED fine-tuned on BookSum; AllenAI also published LED checkpoints for arXiv and PubMed.
- **Good at:** Long-input abstractive summaries where a long-context seq2seq is wanted.
- **Weak at:** Heavier than LongT5-base and superseded by LLMs with longer context.
- **What people say:** Users ask about the hardware needed to run it, and one reports out-of-memory errors when partitioning training across four V100 GPUs with DeepSpeed. Another reports that summaries of financial reports get key numbers wrong after fine-tuning, and asks for workarounds.
- **Links:** [Hugging Face](https://huggingface.co/pszemraj/led-large-book-summary) · [Paper](https://arxiv.org/abs/2004.05150)
- **Discussion:** [1](https://huggingface.co/pszemraj/led-large-book-summary/discussions/1) · [2](https://huggingface.co/pszemraj/led-large-book-summary/discussions/20) · [3](https://huggingface.co/pszemraj/led-large-book-summary/discussions/19)
- **Popularity:** 121 Hugging Face likes · 4,557 recent downloads · licence on record: apache-2.0

### MEETING_SUMMARY (BART-large fine-tune)

**neural-model** · by knkarthick (community) · 406M params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022 · stale

- **What it does:** BART-large tuned on dialogue and meeting-style data; sibling checkpoints combine SAMSum, DialogSum and AMI.
- **Good at:** Short dialogue and meeting-chat summaries on CPU.
- **Weak at:** Short context, no speaker or action-item structure, outclassed by LFM2-Transcript and 4B+ LLMs.
- **What people say:** Several threads report a token-length error on inputs longer than the model's 1024-token limit, including one where the same text works in the hosted inference API. Users also ask how to lengthen summaries, and a reply says the output length would need retraining.
- **Links:** [Hugging Face](https://huggingface.co/knkarthick/MEETING_SUMMARY)
- **Discussion:** [1](https://huggingface.co/knkarthick/MEETING_SUMMARY/discussions/12) · [2](https://huggingface.co/knkarthick/MEETING_SUMMARY/discussions/6) · [3](https://huggingface.co/knkarthick/MEETING_SUMMARY/discussions/9) · [4](https://huggingface.co/knkarthick/MEETING_SUMMARY/discussions/2)
- **Popularity:** 199 Hugging Face likes · 52,135 recent downloads · licence on record: apache-2.0

### mT5 multilingual XL-Sum

**neural-model** · by BUET CSE NLP · 580M params · needs about 1.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Not tagged on the Hub card; the XL-Sum data is non-commercial, so treat as non-commercial until checked · released 2021 · stale

- **What it does:** mT5 fine-tuned on XL-Sum for one-sentence news summaries across 45 languages, including many low-resource ones (Amharic, Bengali, Hausa, Swahili, Urdu and more).
- **Good at:** Multilingual and low-resource-language summaries where small LLMs are weak.
- **Weak at:** News-headline style only; unclear licence; no updates since 2022.
- **Research note (no link, unverified):** It remains the default multilingual summarization checkpoint in demos.
- **Links:** [Hugging Face](https://huggingface.co/csebuetnlp/mT5_multilingual_XLSum)
- **Popularity:** 334 Hugging Face likes · 59,692 recent downloads

### PEGASUS (xsum, cnn_dailymail, large)

**neural-model** · by Google · 568M params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Not stated on the model card (code is Apache-2.0); confirm before commercial use · released 2020 · superseded

- **What it does:** Summarization-specific pre-training (gap-sentence generation); the xsum variant writes one-sentence summaries.
- **Good at:** Short, single-sentence headline-style summaries.
- **Weak at:** Often hallucinates details; trained on news only.
- **What people say:** A user reports the xsum model giving a wrong summary and a reply suggests switching to BART-large-CNN instead.
- **Links:** [Hugging Face](https://huggingface.co/google/pegasus-xsum) · [Paper](https://arxiv.org/abs/1912.08777)
- **Discussion:** [1](https://huggingface.co/google/pegasus-xsum/discussions/16)
- **Popularity:** 227 Hugging Face likes · 90,986 recent downloads

### pszemraj book-summary family (PEGASUS-X large, LongT5-XL)

**neural-model** · by Peter Szemraj (community) · 0.57B (PEGASUS-X), 2.8B (LongT5-XL) params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 / BSD-3-Clause · released 2022-09 · stale

- **What it does:** Larger long-input seq2seq summarisers fine-tuned on book chapters, sibling of the LongT5 base and LED entries; they take 16K tokens and produce chapter-style narrative summaries.
- **Good at:** Long narrative or lecture text on CPU or small GPUs without an LLM.
- **Weak at:** Tuned on book summaries, so output reads like a story recap; frozen since 2022-2023 and not instruction-following.
- **Research note (no link, unverified):** Both are on the Hub with modest usage (low hundreds of downloads recently) but remain the commonly named non-LLM options for 16K-token inputs.
- **Links:** [Hugging Face](https://huggingface.co/pszemraj/pegasus-x-large-book-summary)
- **Family** (as declared on Hugging Face): fine-tuned from [google/pegasus-x-large](https://huggingface.co/google/pegasus-x-large)
- **Popularity:** 37 Hugging Face likes · 172 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co/models?pipeline_tag=summarization (sort by trending)
- Liquid AI LEAP and AMD GAIA blogs for on-device meeting summarizers
- r/LocalLLaMA summarization and meeting-notes threads
- HF discussion on summarization pipeline removal in transformers v5
- Faithfulness benchmarks such as FaithBench and UniSumEval (papers on arXiv)
- huggingface.co/models?pipeline_tag=summarization sorted by newest (shows the LLM-fine-tune wave)
- microsoft/Aion-Instruct-Preview-Sample on GitHub
- huggingface.co/mradermacher and unsloth GGUF uploads of new summariser fine-tunes
