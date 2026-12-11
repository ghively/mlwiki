# Controllable text rewriting and detoxification (CoEdIT, ParaDetox style)

*Family: [Documents & text](README.md) · 12 entries · maturity: moving-fast · researched 2026-12-02*

Rewrites a sentence under an instruction or constraint (fix grammar, simplify, make formal, paraphrase, remove toxicity) while preserving meaning.

**Uses:** Grammar and fluency fixing inside editors; Simplifying text for readers at a lower reading level; Rewriting toxic comments into neutral ones; Formal or informal tone conversion and paraphrasing

## State of play

The specialist models date from 2021-2023: CoEdIT (Grammarly, Flan-T5 fine-tunes at 0.8B, 3B and 11B), ParaDetox BART and T5 detoxifiers, GECToR (tag-not-rewrite grammar correction), and MUSS for simplification. Several are non-commercial, and CoEdIT's own licence is CC-BY-NC. The multilingual detoxification line continued through the CLEF TextDetox shared tasks (mT5-XL and mBART baselines), and tiny community models like Minibase Detoxify-Small appeared in 2025. In day-to-day use most people now prompt a general small instruct LLM for rewriting, so the specialists matter mainly where size, speed or determinism is the point. Toxicity classifiers such as Detoxify and the TextDetox XLM-R model usually act as the judge for detox outputs.

## What's still missing

Nothing recent: the specialist rewriting models are 2020-2023 and often non-commercial. There is no open instruction-following edit model with a permissive licence and published edit-task coverage newer than CoEdIT, and no multilingual CoEdIT equivalent.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Detoxify (toxicity classifier)](#detoxify-toxicity-classifier) | neural-model | 0.7 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Gemma 3 27B-it QAT (Q4_0 / Q5_K_M)](#gemma-3-27b-it-qat-q4_0--q5_k_m) | neural-model | 19 GB | 32 GB class | nvidia, apple, amd, cpu | Gemma | active |
| [Minibase Detoxify-Language-Small](#minibase-detoxify-language-small) | neural-model | 0.3 GB | ≤16 GB | cpu, phone, apple, nvidia | Apache-2.0 | maintained |
| [Mistral Small 3.2 24B Instruct (Q8_0)](#mistral-small-32-24b-instruct-q8_0) | neural-model | 27 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [ParaDetox detoxifiers (bart-base-detox, t5-paranmt-detox)](#paradetox-detoxifiers-bart-base-detox-t5-paranmt-detox) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | OpenRAIL++ | maintained |
| [TextDetox multilingual detox baselines (mT5-XL, mBART)](#textdetox-multilingual-detox-baselines-mt5-xl-mbart) | neural-model | 8 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [TextDetox XLM-R toxicity classifier v2](#textdetox-xlm-r-toxicity-classifier-v2) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | OpenRAIL++ | maintained |
| [chatgpt_paraphraser_on_T5_base](#chatgpt_paraphraser_on_t5_base) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, browser | OpenRAIL | stale |
| [CoEdIT (large / xl / xxl)](#coedit-large--xl--xxl) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0, non-commercial | stale |
| [CoEdIT-small (community port)](#coedit-small-community-port) | neural-model | 0.5 GB | ≤16 GB | cpu, phone, browser, apple, nvidia | Apache-2.0 per card (training dataset licence not stated) | stale |
| [GECToR](#gector) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [T5 grammar-correction fine-tunes (vennify, pszemraj)](#t5-grammar-correction-fine-tunes-vennify-pszemraj) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, browser | CC-BY-NC-SA-4.0 (vennify t5-base); CC-BY-NC-SA-4.0 or Apache-2.0 (pszemraj flan-t5-large-grammar-synthesis) | stale |

## Entries

### Detoxify (toxicity classifier)

**neural-model** · by Unitary · BERT-base, RoBERTa-base, XLM-R-base, plus ALBERT small variants params · needs about 0.7 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-09 · active

- **What it does:** Toxic-comment classifiers (original, unbiased, multilingual for seven languages). Used as the judge to check whether a rewrite is still toxic and to filter content before or after rewriting.
- **Good at:** Easy pip install and active maintenance; the update of 2026-10 added modern Python and a ModernBERT training config.
- **Weak at:** The authors warn that swearing or insults are likely flagged as toxic regardless of intent, and that it can disadvantage vulnerable groups.
- **What people say:** Users have hit import errors when loading the models through torch hub. Contributors have added offline loading from a local path, a package refactor and install extras for training.
- **Links:** [Hugging Face](https://huggingface.co/unitary/toxic-bert) · [Repo](https://github.com/unitaryai/detoxify)
- **Discussion:** [1](https://github.com/unitaryai/detoxify/pull/20) · [2](https://github.com/unitaryai/detoxify/pull/39) · [3](https://github.com/unitaryai/detoxify/pull/38)
- **Popularity:** 1,322 GitHub stars · 231 Hugging Face likes · 87,555 recent downloads · licence on record: apache-2.0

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

### Minibase Detoxify-Language-Small

**neural-model** · by Minibase · tiny (card figures inconsistent; about 100-145 MB file) params · needs about 0.3 GB of memory (estimate) · runs on cpu, phone, apple, nvidia · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** Very small Llama-architecture model fine-tuned on toxic-neutral pairs; runs in llama.cpp and rewrites toxic text into milder text.
- **Good at:** Fits anywhere including phones and CPU-only servers.
- **Weak at:** 1,024-token context; the card itself says it compares unfavourably with the BART-base baseline; misses sarcasm and slang.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Minibase/Detoxify-Language-Small)
- **Popularity:** 2 Hugging Face likes · 240 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Minibase-Detoxify-Small is a compact language model fine-tuned specifically for text detoxification tasks.” [source](https://huggingface.co/Minibase/Detoxify-Language-Small)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It takes toxic or inappropriate text as input and generates cleaned, non-toxic versions while preserving the original meaning and intent as much as possible.” [source](https://huggingface.co/Minibase/Detoxify-Language-Small)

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

### ParaDetox detoxifiers (bart-base-detox, t5-paranmt-detox)

**neural-model** · by SkolTech NLP (s-nlp) · 0.14B (BART-base), 0.22B (T5) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: OpenRAIL++ · released 2022-03 · maintained

- **What it does:** English text detoxification models trained on the ParaDetox parallel corpus of toxic sentences with non-toxic rewrites (ACL 2022). They rewrite a toxic sentence while keeping the content.
- **Good at:** Small, fast, and the standard English baseline for detox research.
- **Weak at:** English only; the card has no limitations section; very short rewrites can sound stilted.
- **What people say:** Users have hit a TypeError in the CoLA acceptability evaluation step and have asked for the 671-pair test split of the ParaDetox dataset, which was not released.
- **Links:** [Hugging Face](https://huggingface.co/s-nlp/bart-base-detox) · [Repo](https://github.com/s-nlp/paradetox)
- **Family** (as declared on Hugging Face): fine-tuned from [facebook/bart-base](https://huggingface.co/facebook/bart-base)
- **Discussion:** [1](https://github.com/s-nlp/paradetox/issues/3) · [2](https://github.com/s-nlp/paradetox/issues/2)
- **Popularity:** 33 GitHub stars · 12 Hugging Face likes · 371 recent downloads · licence on record: openrail++

### TextDetox multilingual detox baselines (mT5-XL, mBART)

**neural-model** · by TextDetox / PAN CLEF shared task organisers · 4B (mT5-XL); mBART baseline smaller params · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024 · maintained

- **What it does:** Baseline detoxification models from the CLEF 2024 TextDetox task, trained on the multilingual ParaDetox corpus covering nine languages.
- **Good at:** The only open multilingual detox rewriters with a shared-task evaluation behind them.
- **Weak at:** Baselines trained on the dev split only; the mT5-XL is stored in float32 so it needs about 8 GB in half precision; no limitations section.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/textdetox/mt5-xl-detox-baseline)
- **Family** (as declared on Hugging Face): fine-tuned from [google/mt5-xl](https://huggingface.co/google/mt5-xl)
- **Popularity:** 2 Hugging Face likes · 26 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “The model is developed as a baseline for TextDetox CLEF-2024 shared task.” [source](https://huggingface.co/textdetox/mt5-xl-detox-baseline)

### TextDetox XLM-R toxicity classifier v2

**neural-model** · by TextDetox · 0.56B (XLM-R large) params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: OpenRAIL++ · released 2025-03 · maintained

- **What it does:** Multilingual toxicity classifier used as the evaluation judge in the multilingual detox shared tasks.
- **Good at:** Covers many languages with one checkpoint.
- **Weak at:** Large for a classifier; OpenRAIL++ use restrictions apply.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/textdetox/xlmr-large-toxicity-classifier-v2)
- **Family** (as declared on Hugging Face): fine-tuned from [FacebookAI/xlm-roberta-large](https://huggingface.co/FacebookAI/xlm-roberta-large)
- **Popularity:** 15 Hugging Face likes · 7,288 recent downloads · licence on record: openrail++

### chatgpt_paraphraser_on_T5_base

**neural-model** · by community (humarin) · 0.22B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: OpenRAIL · released 2023-03 · stale

- **What it does:** T5-base paraphraser, one of the most downloaded paraphrase models, with an ONNX port for browsers.
- **Good at:** Quick local paraphrase with diverse outputs.
- **Weak at:** Not meaning-controlled; no formal or tone control.
- **What people say:** One thread reports a CPU and CUDA device mismatch error, which a reply resolved with device-placement code. Users report that parameters sent to a hosted inference endpoint are not applied, and ask for the exact generation settings behind the demo, since the model card gives no ranges. A citation request was answered in the discussion.
- **Links:** [Hugging Face](https://huggingface.co/humarin/chatgpt_paraphraser_on_T5_base)
- **Family** (as declared on Hugging Face): fine-tuned from [google-t5/t5-base](https://huggingface.co/google-t5/t5-base)
- **Discussion:** [1](https://huggingface.co/humarin/chatgpt_paraphraser_on_T5_base/discussions/15) · [2](https://huggingface.co/humarin/chatgpt_paraphraser_on_T5_base/discussions/12) · [3](https://huggingface.co/humarin/chatgpt_paraphraser_on_T5_base/discussions/4) · [4](https://huggingface.co/humarin/chatgpt_paraphraser_on_T5_base/discussions/2)
- **Popularity:** 197 Hugging Face likes · 11,236 recent downloads · licence on record: openrail

### CoEdIT (large / xl / xxl)

**neural-model** · by Grammarly · 0.8B (large), 3B (xl), 11B (xxl) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0, non-commercial · released 2023-05 · stale

- **What it does:** Flan-T5 fine-tuned on instructions such as fix grammar, make it simpler, make it formal, paraphrase and coherence edits. You prefix the text with an instruction and it returns the edited text.
- **Good at:** Small enough for a laptop (the large size) and trained directly for the edit tasks writers want.
- **Weak at:** Non-commercial; English; no model updates since 2024; the card has no limitations section.
- **What people say:** Only two threads on the large model, one asking for ONNX files and one a README edit. Third parties re-exported it to ONNX and candle, which shows interest in local use.
- **Links:** [Hugging Face](https://huggingface.co/grammarly/coedit-large) · [Repo](https://github.com/vipulraheja/coedit) · [Paper](https://arxiv.org/abs/2305.09857)
- **Discussion:** [1](https://huggingface.co/grammarly/coedit-large/discussions)
- **Popularity:** 149 GitHub stars · 163 Hugging Face likes · 2,530 recent downloads · licence on record: cc-by-nc-4.0
- **Discussions that name it:** [1](https://github.com/vipulraheja/coedit/issues/3) · [2](https://github.com/vipulraheja/coedit/issues/1)

### CoEdIT-small (community port)

**neural-model** · by community (jbochi) · 77M (Flan-T5-small) params · needs about 0.5 GB of memory (estimate) · runs on cpu, phone, browser, apple, nvidia · licence: Apache-2.0 per card (training dataset licence not stated) · released 2023-11 · stale

- **What it does:** Flan-T5-small fine-tuned on the CoEdIT dataset, with base-size and candle-quantized versions, for the smallest possible edit model.
- **Good at:** Runs almost anywhere including the browser and phones.
- **Weak at:** Card is empty beyond hyperparameters; smaller models make weaker edits; dataset licence is unclear.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/jbochi/coedit-small)
- **Family** (as declared on Hugging Face): fine-tuned from [google/flan-t5-small](https://huggingface.co/google/flan-t5-small)
- **Popularity:** 1 Hugging Face likes · 250 recent downloads · licence on record: apache-2.0

### GECToR

**neural-model** · by Grammarly · encoder-sized (BERT, RoBERTa or XLNet base/large) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020-05 · stale

- **What it does:** Grammatical error correction as sequence tagging: it predicts edit tags per token rather than rewriting the sentence, which the authors say is up to ten times faster than seq2seq. The repo also covers simplification by tagging.
- **Good at:** Fast, predictable, surgical corrections that do not rewrite your sentence.
- **Weak at:** Python 3.7-era AllenNLP stack; English; repo notes scores shift with newer transformers; ports exist (gotutiyan and proofbird on Hugging Face, including several languages).
- **Research note (no link, unverified):** The repo has about 20 open issues and community re-ports on Hugging Face cover other languages.
- **Links:** [Repo](https://github.com/grammarly/gector)
- **Popularity:** 982 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35330092) · [2](https://github.com/grammarly/gector/issues/163) · [3](https://github.com/grammarly/gector/issues/11)

### T5 grammar-correction fine-tunes (vennify, pszemraj)

**neural-model** · by community · T5-base (about 0.22B) and Flan-T5-large (0.78B) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: CC-BY-NC-SA-4.0 (vennify t5-base); CC-BY-NC-SA-4.0 or Apache-2.0 (pszemraj flan-t5-large-grammar-synthesis) · released 2022 · stale

- **What it does:** Community T5 models that take a sentence and return a corrected one. vennify/t5-base-grammar-correction is among the most downloaded grammar models on Hugging Face.
- **Good at:** Easy drop-in grammar fixing with transformers or in-browser runtimes.
- **Weak at:** Licence tags vary and several are non-commercial; short-sentence training; may over-rewrite.
- **What people say:** Users ask how to extract the types and locations of grammar errors with this model, and a reply suggests a rule-based checker such as LanguageTool instead. One thread reports that the model flags word choices, such as synonyms, as spelling errors.
- **Links:** [Hugging Face](https://huggingface.co/vennify/t5-base-grammar-correction)
- **Discussion:** [1](https://huggingface.co/vennify/t5-base-grammar-correction/discussions/1) · [2](https://huggingface.co/vennify/t5-base-grammar-correction/discussions/9)
- **Popularity:** 187 Hugging Face likes · 331,981 recent downloads · licence on record: cc-by-nc-sa-4.0

## Where to watch

- huggingface.co/grammarly
- huggingface.co/s-nlp and huggingface.co/textdetox
- CLEF PAN TextDetox shared task pages
- BEA workshop (grammatical error correction and text editing)
