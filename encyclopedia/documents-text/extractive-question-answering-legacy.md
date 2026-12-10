# Extractive question answering (legacy)

*Family: [Documents & text](README.md) · 16 entries · maturity: mature · researched 2026-12-02*

Given a question and a passage, points to the exact span of the passage that answers it (or says there is no answer), instead of writing new text.

**Uses:** verbatim answer extraction with a source span for citation; cheap reader stage after retrieval; FAQ and support-document lookup; on-device or browser question answering; hallucination-averse answering over contracts and papers

## State of play

SQuAD-style extractive readers (RoBERTa, DistilBERT, MiniLM, DeBERTa-v3 and multilingual XLM-R fine-tunes) dominate the Hub's question-answering tag and are frozen since 2019-2022; deepset's SQuAD 2.0 models are the usual picks, and the FARM training framework behind them is archived. In the LLM era most RAG stacks use a generative reader, but extractive models survive where a verbatim span, low cost, CPU-only inference or no-hallucination guarantees matter. An older controlled study found generative readers better on long contexts and extractive readers better on short contexts and out-of-domain, and a 2026 paper reports a 150M ModernBERT token classifier beating the strongest LLM extractor it tested at pulling relevant verbatim spans (authors' own evaluation). Open problems are long passages (512-token windows), multi-hop questions, and the lack of maintained modern encoders fine-tuned for extractive QA. One observation from the Hub in December 2026: most fresh uploads under the question-answering tag are no longer encoder readers but LLM LoRA fine-tunes (domain medical and SQuAD QLoRAs of 8B models), so the old encoders now live mostly as RAG answer-span extractors and highlighters (VerbatimRAG, Provence-style models).

## What's still missing

No maintained modern-encoder (ModernBERT, mmBERT, Ettin) SQuAD 2.0 reader from a major lab; extractive QA for long documents still relies on chunking and 2019-2022 checkpoints.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [deberta-v3-large-squad2 (and base)](#deberta-v3-large-squad2-and-base) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 | maintained |
| [distilbert-base-cased-distilled-squad](#distilbert-base-cased-distilled-squad) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, phone, browser | Apache-2.0 | maintained |
| [Haystack ExtractiveReader (and archived FARM)](#haystack-extractivereader-and-archived-farm) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [mdeberta-v3-base-squad2](#mdeberta-v3-base-squad2) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [minilm-uncased-squad2](#minilm-uncased-squad2) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia, phone, browser | CC-BY-4.0 | maintained |
| [roberta-base-squad2](#roberta-base-squad2) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | CC-BY-4.0 | maintained |
| [roberta-large-squad2](#roberta-large-squad2) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 | maintained |
| [tinyroberta-squad2](#tinyroberta-squad2) | neural-model | 0.35 GB | ≤16 GB | cpu, nvidia, phone, browser | CC-BY-4.0 | maintained |
| [Transformers.js question-answering pipeline](#transformersjs-question-answering-pipeline) | library | 0.3 GB | ≤16 GB | browser, cpu, phone | Apache-2.0 | active |
| [VerbatimRAG extractor (verbatim-rag-modern-bert-v2, acl-verbatim-modernbert)](#verbatimrag-extractor-verbatim-rag-modern-bert-v2-acl-verbatim-modernbert) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 on the model cards (repo code is MIT) | active |
| [xlm-roberta-base-squad2 (and large)](#xlm-roberta-base-squad2-and-large) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 | maintained |
| [bert-large-uncased-whole-word-masking-finetuned-squad](#bert-large-uncased-whole-word-masking-finetuned-squad) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | superseded |
| [koelectra-small-v2-distilled-korquad-384](#koelectra-small-v2-distilled-korquad-384) | neural-model | 0.1 GB | ≤16 GB | cpu, phone | Not tagged on the card | stale |
| [mobilebert-uncased-squad-v2](#mobilebert-uncased-squad-v2) | neural-model | 0.15 GB | ≤16 GB | cpu, phone, browser | MIT | stale |
| [Splinter (few-shot span selection)](#splinter-few-shot-span-selection) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [UnifiedQA (T5)](#unifiedqa-t5) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | Not tagged on the Hub card | superseded |

## Entries

### deberta-v3-large-squad2 (and base)

**neural-model** · by deepset · 434M (large) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 · released 2022 · maintained

- **What it does:** DeBERTa-v3 fine-tuned on SQuAD 2.0, deepset's most accurate English reader.
- **Good at:** Best extractive accuracy in the deepset line when GPU or fast CPU is available.
- **Weak at:** Slower; DeBERTa fine-tunes can be touchy about hyperparameters.
- **What people say:** One thread asks what score threshold to use for no answer, and the thread shows no reply to it.
- **Links:** [Hugging Face](https://huggingface.co/deepset/deberta-v3-large-squad2)
- **Discussion:** [1](https://huggingface.co/deepset/deberta-v3-large-squad2/discussions/7)
- **Popularity:** 52 Hugging Face likes · 13,567 recent downloads · licence on record: cc-by-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “It's been trained on question-answer pairs, including unanswerable questions, for the task of Extractive Question Answering.” [source](https://huggingface.co/deepset/deberta-v3-large-squad2)

### distilbert-base-cased-distilled-squad

**neural-model** · by Hugging Face · 65M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: Apache-2.0 · released 2019 · maintained

- **What it does:** DistilBERT distilled on SQuAD 1.1; the stock model in the transformers question-answering pipeline docs, with an ONNX build for Transformers.js in the browser.
- **Good at:** Smallest well-supported QA model for browser demos and CPU serving.
- **Weak at:** SQuAD 1.1 means it always returns some span, even when the passage has no answer.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/distilbert/distilbert-base-cased-distilled-squad)
- **Family** (as declared on Hugging Face): others here built on it: [Transformers.js question-answering pipeline](../documents-text/extractive-question-answering-legacy.md#transformersjs-question-answering-pipeline)
- **Popularity:** 281 Hugging Face likes · 145,255 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DistilBERT is a small, fast, cheap and light Transformer model trained by distilling BERT base.” [source](https://huggingface.co/distilbert/distilbert-base-cased-distilled-squad)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model can be used for question answering.” [source](https://huggingface.co/distilbert/distilbert-base-cased-distilled-squad)

### Haystack ExtractiveReader (and archived FARM)

**library** · by deepset · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2020 · maintained

- **What it does:** Haystack's reader component wraps these SQuAD-style models for retrieval pipelines; the older FARM training framework behind deepset's models is archived (last push 2023).
- **Good at:** Plugging an extractive reader after a retriever with confidence scores and span offsets.
- **Weak at:** Retired FARM means training recipes now live in plain transformers.
- **Research note (no link, unverified):** Haystack itself is actively developed (pushed Dec 2026); the extractive component is a niche within it.
- **Links:** [Repo](https://github.com/deepset-ai/haystack)
- **Popularity:** 27,156 GitHub stars · licence on record: Apache-2.0

### mdeberta-v3-base-squad2

**neural-model** · by timpal0l (community) · 278M params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2022 · maintained

- **What it does:** Multilingual DeBERTa-v3 fine-tuned on SQuAD 2.0.
- **Good at:** Multilingual extractive QA with a stronger encoder than XLM-R base.
- **Weak at:** Community checkpoint with a thin card.
- **Research note (no link, unverified):** Gets unusual likes for a community QA model.
- **Links:** [Hugging Face](https://huggingface.co/timpal0l/mdeberta-v3-base-squad2)
- **Family** (as declared on Hugging Face): fine-tuned from [microsoft/mdeberta-v3-base](https://huggingface.co/microsoft/mdeberta-v3-base)
- **Popularity:** 261 Hugging Face likes · 6,694 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “DeBERTa improves the BERT and RoBERTa models using disentangled attention and enhanced mask decoder.” “The mDeBERTa V3 base model comes with 12 layers and a hidden size of 768.” [source](https://huggingface.co/timpal0l/mdeberta-v3-base-squad2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It has been finetuned for 3 epochs on SQuAD2.0.” [source](https://huggingface.co/timpal0l/mdeberta-v3-base-squad2)

### minilm-uncased-squad2

**neural-model** · by deepset · 33M params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: CC-BY-4.0 · released 2020 · maintained

- **What it does:** MiniLM fine-tuned on SQuAD 2.0: the smallest of deepset's readers.
- **Good at:** Tiny footprint, fast on weak CPUs.
- **Weak at:** Lowest accuracy in the family; uncased, English only.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/deepset/minilm-uncased-squad2)
- **Popularity:** 48 Hugging Face likes · 10,318 recent downloads · licence on record: cc-by-4.0

### roberta-base-squad2

**neural-model** · by deepset · 124M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: CC-BY-4.0 · released 2019 · maintained

- **What it does:** RoBERTa-base fine-tuned on SQuAD 2.0, so it can also answer 'no answer'; the long-time default extractive reader and the one many Haystack and transformers examples load.
- **Good at:** Fast CPU question answering over short passages with a confidence score and character offsets.
- **Weak at:** 512-token window; English; struggles with multi-sentence reasoning.
- **Research note (no link, unverified):** By far the most downloaded extractive QA checkpoint; practitioners mostly treat it as plumbing. Its HF discussion tab is mostly spam and housekeeping.
- **Links:** [Hugging Face](https://huggingface.co/deepset/roberta-base-squad2)
- **Family** (as declared on Hugging Face): fine-tuned from [RoBERTa (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#roberta-base-large)
- **Popularity:** 962 Hugging Face likes · 335,594 recent downloads · licence on record: cc-by-4.0

### roberta-large-squad2

**neural-model** · by deepset · 355M params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 · released 2022 · maintained

- **What it does:** Larger deepset SQuAD 2.0 reader that can answer or say no answer, a step up from roberta-base when accuracy matters more than speed.
- **Good at:** Higher-recall span extraction from English passages with unanswerable detection.
- **Weak at:** 512-token windows and English only; training data is Wikipedia-style.
- **Research note (no link, unverified):** Still pulled around 10 thousand times recently; people usually choose the base or tinyroberta for CPU speed.
- **Links:** [Hugging Face](https://huggingface.co/deepset/roberta-large-squad2)
- **Family** (as declared on Hugging Face): fine-tuned from [FacebookAI/roberta-large](https://huggingface.co/FacebookAI/roberta-large)
- **Popularity:** 30 Hugging Face likes · 9,765 recent downloads · licence on record: cc-by-4.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “You can use this model in Haystack to do extractive question answering on documents.” [source](https://huggingface.co/deepset/roberta-large-squad2)

### tinyroberta-squad2

**neural-model** · by deepset · 82M params · needs about 0.35 GB of memory (estimate) · runs on cpu, nvidia, phone, browser · licence: CC-BY-4.0 · released 2020 · maintained

- **What it does:** Distilled version of roberta-base-squad2 with 6 layers, aimed at about twice the speed.
- **Good at:** Low-latency CPU serving of extractive QA.
- **Weak at:** Some accuracy loss versus the teacher; same 512-token limit.
- **Research note (no link, unverified):** A frequent choice when latency matters.
- **Links:** [Hugging Face](https://huggingface.co/deepset/tinyroberta-squad2)
- **Popularity:** 115 Hugging Face likes · 160,995 recent downloads · licence on record: cc-by-4.0

### Transformers.js question-answering pipeline

**library** · by Hugging Face · needs about 0.3 GB of memory (estimate) · runs on browser, cpu, phone · licence: Apache-2.0 · released 2023 · active

- **What it does:** Runs ONNX versions of the DistilBERT and similar SQuAD readers in the browser or Node with no server.
- **Good at:** Private, in-page extractive QA without sending text anywhere.
- **Weak at:** Model download size on first load; limited to the converted checkpoints.
- **What people say:** Developers have run Transformers.js in React Native and asked for Deno support, which hit a browser typed-array check in a dependency. The v3 release added WebGPU support for in-browser inference.
- **Links:** [Hugging Face](https://huggingface.co/Xenova/distilbert-base-cased-distilled-squad) · [Repo](https://github.com/huggingface/transformers.js)
- **Family** (as declared on Hugging Face): quantized from [distilbert-base-cased-distilled-squad](../documents-text/extractive-question-answering-legacy.md#distilbert-base-cased-distilled-squad)
- **Discussion:** [1](https://github.com/huggingface/transformers.js/pull/118) · [2](https://github.com/huggingface/transformers.js/issues/78) · [3](https://github.com/huggingface/transformers.js/pull/545)
- **Popularity:** 16,466 GitHub stars · 6 Hugging Face likes · 3,052 recent downloads · licence on record: Apache-2.0

### VerbatimRAG extractor (verbatim-rag-modern-bert-v2, acl-verbatim-modernbert)

**neural-model** · by KR Labs · about 150M (ModernBERT-base) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 on the model cards (repo code is MIT) · released 2026-04 · active

- **What it does:** ModernBERT token classifiers that mark the verbatim sentences or spans in retrieved text that answer a question, so the system quotes the source instead of generating prose; the ACL-Verbatim variant is tuned on ACL Anthology papers.
- **Good at:** Answers with provenance and no generated words, locally on CPU; handles 8K-token context.
- **Weak at:** Returns existing text only, no synthesis; the paper's results are the authors' own.
- **Research note (no link, unverified):** A 2026 paper argues a 150M ModernBERT extractor beats the best LLM extractor it tested on word-level extraction; independent reports were not found.
- **Links:** [Hugging Face](https://huggingface.co/KRLabsOrg/verbatim-rag-modern-bert-v2) · [Repo](https://github.com/KRLabsOrg/verbatim-rag) · [Paper](https://arxiv.org/abs/2605.21102)
- **Family** (as declared on Hugging Face): fine-tuned from [gte-reranker-modernbert-base](../retrieval-embeddings/rerankers.md#gte-reranker-modernbert-base)
- **Popularity:** 210 GitHub stars · 15 Hugging Face likes · 1,117 recent downloads · licence on record: apache-2.0

### xlm-roberta-base-squad2 (and large)

**neural-model** · by deepset · 277M (base) params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 · released 2021 · maintained

- **What it does:** Multilingual extractive reader fine-tuned on English SQuAD 2.0 that transfers zero-shot to other languages.
- **Good at:** Non-English extractive QA when no local-language SQuAD model exists.
- **Weak at:** Transfer quality varies by language; large variant is heavier.
- **What people say:** Users ask whether the model is case sensitive, and a reply points to do_lower_case being false in the tokenizer config. Another asks which German data was used, and the authors say it was fine-tuned on English SQuAD 2.0 and evaluated on German.
- **Links:** [Hugging Face](https://huggingface.co/deepset/xlm-roberta-base-squad2)
- **Discussion:** [1](https://huggingface.co/deepset/xlm-roberta-base-squad2/discussions/3) · [2](https://huggingface.co/deepset/xlm-roberta-base-squad2/discussions/6)
- **Popularity:** 26 Hugging Face likes · 60,917 recent downloads · licence on record: cc-by-4.0

### bert-large-uncased-whole-word-masking-finetuned-squad

**neural-model** · by Google / Hugging Face · 335M params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2019 · superseded

- **What it does:** BERT-large with whole-word masking fine-tuned on SQuAD 1.1; the high-accuracy BERT reference reader.
- **Good at:** Reference reader for reproducing older QA results.
- **Weak at:** Larger and slower than RoBERTa/DeBERTa alternatives and not SQuAD-2.0 aware.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/google-bert/bert-large-uncased-whole-word-masking-finetuned-squad)
- **Popularity:** 192 Hugging Face likes · 26,441 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This model should be used as a question-answering model.” [source](https://huggingface.co/google-bert/bert-large-uncased-whole-word-masking-finetuned-squad)

### koelectra-small-v2-distilled-korquad-384

**neural-model** · by monologg (community) · 14M params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: Not tagged on the card · released 2020 · stale

- **What it does:** Tiny Korean ELECTRA distilled on KorQuAD; a well-used example of a language-specific extractive reader.
- **Good at:** Korean extractive QA at almost no cost.
- **Weak at:** Korean only; tiny capacity.
- **Research note (no link, unverified):** High download counts suggest it is embedded in Korean-language pipelines.
- **Links:** [Hugging Face](https://huggingface.co/monologg/koelectra-small-v2-distilled-korquad-384)
- **Popularity:** 7 Hugging Face likes · 165,950 recent downloads

### mobilebert-uncased-squad-v2

**neural-model** · by csarron (community) · 25M params · needs about 0.15 GB of memory (estimate) · runs on cpu, phone, browser · licence: MIT · released 2020 · stale

- **What it does:** MobileBERT fine-tuned on SQuAD 2.0 for phone-class devices.
- **Good at:** Very small and fast extractive QA on mobile or edge CPUs.
- **Weak at:** Lower accuracy than DistilBERT/RoBERTa readers; no maintenance.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/csarron/mobilebert-uncased-squad-v2)
- **Popularity:** 8 Hugging Face likes · 12,172 recent downloads · licence on record: mit

### Splinter (few-shot span selection)

**neural-model** · by Tel Aviv University (tau) · about 110M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021 · stale

- **What it does:** Encoder pre-trained with recurring-span selection so it needs very few labelled QA examples to become a reader.
- **Good at:** Building a reader for a new domain from a handful of labelled examples.
- **Weak at:** Research checkpoint with minimal maintenance.
- **What people say:** One thread asks why the tokenizer orders the question and context differently from the paper, and a reply explains the default tokenization.
- **Links:** [Hugging Face](https://huggingface.co/tau/splinter-base-qass)
- **Discussion:** [1](https://huggingface.co/tau/splinter-base-qass/discussions/1)
- **Popularity:** 1 Hugging Face likes · 185 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “The prime use for this model is few-shot extractive QA.” [source](https://huggingface.co/tau/splinter-base-qass)

### UnifiedQA (T5)

**neural-model** · by Allen AI · 220M (base) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: Not tagged on the Hub card · released 2020 · superseded

- **What it does:** T5 trained on many QA formats (extractive, multiple-choice, yes/no, abstractive) with one text-to-text interface.
- **Good at:** One model for several QA shapes, a precursor of instruction tuning.
- **Weak at:** Surpassed by Flan-T5 and small instruct LLMs.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/allenai/unifiedqa-t5-base)
- **Popularity:** 12 Hugging Face likes · 805 recent downloads

## Where to watch

- huggingface.co/models?pipeline_tag=question-answering
- deepset and Haystack releases
- KR Labs VerbatimRAG
- ModernBERT / mmBERT / Ettin fine-tune recipes for span extraction
