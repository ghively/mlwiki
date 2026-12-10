# Tiny title generation

*Family: [Documents & text](README.md) · 12 entries · maturity: mature · researched 2026-12-02*

Creates a short title or label (often three to eight words) for a chat, document, tab group or article using a very small seq2seq or LLM model or a classical heuristic.

**Uses:** naming chat conversations in local UIs; labelling browser tab groups; headline and article title suggestion; titling notes and transcripts; cheap background task model in a chat app

## State of play

The cleanest public example is Firefox's AI tab-group labeller: a flan-t5-base fine-tune distilled into the tiny T5-efficient model, fed by c-TF-IDF keywords, producing one to three word labels. Chat UIs generate titles with a configurable task model, and people have found that choosing a small one matters: issues show titles failing on long contexts and titles silently routed to a different hosted model when no small model is set. The community has produced dedicated small title generators ranging from 6M parameters (Titler) through 80M flan-t5-small to 230M LFM2.5 fine-tunes, and general sub-1B LLMs (Gemma 3 270M, Qwen3 0.6B, SmolLM2 360M) fill the same role through prompting. Older T5 title models for articles and arXiv abstracts remain on the Hub. The practical open problems are consistency, language coverage and keeping the model from being swamped by a long conversation.

## What's still missing

Few dedicated chat-title models and no shared evaluation; most are one-person fine-tunes. Multilingual coverage is thin.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Chat-Titles-230M](#chat-titles-230m) | neural-model | 0.3 GB | ≤16 GB | cpu, phone, nvidia, apple | Apache-2.0 declared on the fine-tune; base LFM2.5 licence is listed as other | active |
| [Extractive and heuristic titling (first-line truncation, KeyBERT, YAKE, c-TF-IDF)](#extractive-and-heuristic-titling-first-line-truncation-keybert-yake-c-tf-idf) | classical-method | 50 MB | ≤16 GB | cpu, mcu, browser | varies by library | active |
| [LFM2.5-230M OpenCode Title Generator](#lfm25-230m-opencode-title-generator) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | other (see card) | active |
| [Mozilla smart-tab-topic](#mozilla-smart-tab-topic) | neural-model | 0.2 GB | ≤16 GB | browser, cpu, phone | MPL-2.0 | active |
| [Open WebUI task model (chat titles and tags)](#open-webui-task-model-chat-titles-and-tags) | tool-app | 0.5 GB | ≤16 GB | cpu, nvidia, apple, amd | custom open licence (GitHub reports no single SPDX id) | active |
| [openwebui-title-generator-270m](#openwebui-title-generator-270m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Gemma terms | maintained |
| [Small general instruct LLMs as title generators (Gemma 3 270M, Qwen3 0.6B, Qwen3.5 0.8B, SmolLM2 360M, LFM2 350M)](#small-general-instruct-llms-as-title-generators-gemma-3-270m-qwen3-06b-qwen35-08b-smollm2-360m-lfm2-350m) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, phone, browser | Gemma terms (gated); Apache-2.0 (Qwen3, Qwen3.5, SmolLM2); LFM licence for Liquid | active |
| [Titler (v2 and v1.5)](#titler-v2-and-v15) | neural-model | 30 MB | ≤16 GB | cpu, browser, phone, mcu | Apache-2.0 | active |
| [dafilab chat-title-generator](#dafilab-chat-title-generator) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | stale |
| [Multilingual title and headline generators (sonoisa, gsarti it5, UBC-NLP AraT5)](#multilingual-title-and-headline-generators-sonoisa-gsarti-it5-ubc-nlp-arat5) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-SA-4.0 (Japanese), Apache-2.0 (it5), mixed others | stale |
| [Summarization-based headline models (PEGASUS-XSum, BART-XSum, Falconsai text_summarization)](#summarization-based-headline-models-pegasus-xsum-bart-xsum-falconsai-text_summarization) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT (bart-large-xsum), Apache-2.0 (Falconsai), pegasus-xsum undeclared | stale |
| [T5 article and abstract title generators](#t5-article-and-abstract-title-generators) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, browser | mixed: MIT (czearing), Apache-2.0 (Callidior), many undeclared | stale |

## Entries

### Chat-Titles-230M

**neural-model** · by OleFranz · 0.23B (LFM2.5-230M) params · needs about 0.3 GB of memory (estimate) · runs on cpu, phone, nvidia, apple · licence: Apache-2.0 declared on the fine-tune; base LFM2.5 licence is listed as other · released 2026-05 · active

- **What it does:** LFM2.5-230M fine-tuned on a chat-titles dataset to give short chat titles; GGUF build available.
- **Good at:** Drop-in small model for local chat UIs, with training script on GitHub.
- **Weak at:** Base model licence needs checking; small user base.
- **Research note (no link, unverified):** A couple of hundred downloads of the GGUF.
- **Links:** [Hugging Face](https://huggingface.co/OleFranz/Chat-Titles-230M) · [Repo](https://github.com/OleFranz/Chat-Titles-230M)
- **Family** (as declared on Hugging Face): fine-tuned from [unsloth/LFM2.5-230M](https://huggingface.co/unsloth/LFM2.5-230M)
- **Popularity:** 2 Hugging Face likes · 32 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Chat-Titles-230M is a small chat-title generator fine-tuned on the ogrnz/chat-titles dataset, based on unsloth/LFM2.5-230M.” [source](https://huggingface.co/OleFranz/Chat-Titles-230M)

### Extractive and heuristic titling (first-line truncation, KeyBERT, YAKE, c-TF-IDF)

**classical-method** · by community · needs about 50 MB of memory (estimate) · runs on cpu, mcu, browser · licence: varies by library · released 2014 · active

- **What it does:** Titles made by truncating the first message, picking the top keyword phrases, or filling a template; Mozilla feeds c-TF-IDF keywords into its tiny generator as context.
- **Good at:** Zero model cost and fully predictable.
- **Weak at:** Reads like a keyword list rather than a title.
- **Research note (no link, unverified):** See the keyword extraction category: these methods are the usual pre-step before a generator.
- **Links:** [Repo](https://github.com/mozilla/smart-tab-grouping)
- **Popularity:** 22 GitHub stars · licence on record: MPL-2.0
- **Discussions that name it:** [1](https://github.com/mozilla/smart-tab-grouping/pull/11)

### LFM2.5-230M OpenCode Title Generator

**neural-model** · by kth8 (community) · 230M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: other (see card) · released 2026-09 · active

- **What it does:** 230M Liquid LFM2.5 fine-tune for generating session titles in the OpenCode coding agent, with GGUF builds.
- **Good at:** Tiny task-specific title writer.
- **Weak at:** Tuned for coding sessions.
- **Research note (no link, unverified):** Seen only as GGUF uploads.
- **Links:** [Hugging Face](https://huggingface.co/kth8/LFM2.5-230M-OpenCode-Title-Generator-GGUF)
- **Family** (as declared on Hugging Face): quantized from [kth8/LFM2.5-230M-OpenCode-Title-Generator](https://huggingface.co/kth8/LFM2.5-230M-OpenCode-Title-Generator)
- **Popularity:** 2 Hugging Face likes · 140 recent downloads · licence on record: other

### Mozilla smart-tab-topic

**neural-model** · by Mozilla · about 31M (t5-efficient-tiny distilled from flan-t5-base) params · needs about 0.2 GB of memory (estimate) · runs on browser, cpu, phone · licence: MPL-2.0 · released 2024-12 · active

- **What it does:** Generates a concise 1 to 3 word label for a group of browser tabs from up to three page titles and optional c-TF-IDF keywords; used by Firefox AI-enhanced tab groups.
- **Good at:** Production-grade tiny generator with published training code and a strict input format; filters some swear words.
- **Weak at:** Training data not released; may output 'None' or 'Adult Content' when unsure; English.
- **What people say:** Thirty thousand monthly downloads and an open training repo; the Firefox write-up describes the whole pipeline running inside the browser with local algorithms.
- **Links:** [Hugging Face](https://huggingface.co/Mozilla/smart-tab-topic) · [Repo](https://github.com/mozilla/smart-tab-grouping)
- **Discussion:** [1](https://github.com/mozilla/smart-tab-grouping)
- **Popularity:** 22 GitHub stars · 11 Hugging Face likes · 31,719 recent downloads · licence on record: mpl-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This generative model creates a concise 1-3 word label for a Web Browser's tab group, based on the titles of one or more pages.” [source](https://huggingface.co/Mozilla/smart-tab-topic)
- **Discussions that name it:** [1](https://github.com/mozilla/smart-tab-grouping/pull/11)

### Open WebUI task model (chat titles and tags)

**tool-app** · by Open WebUI · n/a (choose any model) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: custom open licence (GitHub reports no single SPDX id) · released 2023-10 · active

- **What it does:** Chat interface with a separate task-model setting used for title and tag generation so a small fast model can name chats instead of the main model.
- **Good at:** Lets you pair a tiny local title model with a large chat model.
- **Weak at:** Bugs reported where the task model was not used or tasks failed on large prompts.
- **What people say:** Tracker has issues about titles ignoring the task model and about tasks failing on large-context prompts, showing the feature is widely used and fragile.
- **Links:** [Repo](https://github.com/open-webui/open-webui)
- **Discussion:** [1](https://github.com/open-webui/open-webui/pull/18460) · [2](https://github.com/open-webui/open-webui/issues/16236)
- **Popularity:** 160,100 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42810807) · [2](https://news.ycombinator.com/item?id=39412058)

### openwebui-title-generator-270m

**neural-model** · by gghfez (community) · 270M (Gemma 3) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Gemma terms · released 2025-08 · maintained

- **What it does:** Gemma-3-270M fine-tune for Open WebUI's chat-title task, with GGUF.
- **Good at:** Drop-in as the Open WebUI task model.
- **Weak at:** Gemma terms apply.
- **Research note (no link, unverified):** Used as the task model because it is tiny.
- **Links:** [Hugging Face](https://huggingface.co/gghfez/openwebui-title-generator-270m-gguf)
- **Family** (as declared on Hugging Face): quantized from [gghfez/openwebui-title-generator-270m](https://huggingface.co/gghfez/openwebui-title-generator-270m)
- **Popularity:** 4 Hugging Face likes · 347 recent downloads · licence on record: gemma
- **How it works, from the project's page** (picked by a model, not rewritten): “A fine-tuned Gemma 270M model specialized for generating concise, emoji-enhanced titles for chat conversations.” [source](https://huggingface.co/gghfez/openwebui-title-generator-270m-gguf)

### Small general instruct LLMs as title generators (Gemma 3 270M, Qwen3 0.6B, Qwen3.5 0.8B, SmolLM2 360M, LFM2 350M)

**neural-model** · by Google, Alibaba, Hugging Face, Liquid AI · 0.27B to 0.87B params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, phone, browser · licence: Gemma terms (gated); Apache-2.0 (Qwen3, Qwen3.5, SmolLM2); LFM licence for Liquid · released 2024-10 · active

- **What it does:** General sub-1B instruction models prompted to write a title; chat UIs let you assign one as the task model.
- **Good at:** No tuning needed and multi-lingual to varying degrees.
- **Weak at:** Verbose or off-format outputs without a strict prompt; thinking models must have reasoning disabled.
- **What people say:** Open WebUI issues show title and tag tasks failing with a 0.5B Qwen model on large contexts even after shrinking context, and an HN comment says a local server was not used for titles until a separate small model setting was configured.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3-270m-it)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 3 270M](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#gemma-3-270m); others here built on it: [FoodExtract Gemma-3-270M](../long-tail-domains/ingredient-parsing.md#foodextract-gemma-3-270m), [git-diff-to-commit (Gemma 3 270M)](../mid-size-single-job-llms/commit-message-and-pr-review-models.md#git-diff-to-commit-gemma-3-270m)
- **Discussion:** [1](https://github.com/open-webui/open-webui/issues/16236) · [2](https://news.ycombinator.com/item?id=47467464)
- **Popularity:** 743 Hugging Face likes · 29,902 recent downloads · licence on record: gemma

### Titler (v2 and v1.5)

**neural-model** · by Cyronius · 5.84M (v2 Llama-style); 7.6M (v1.5 T5) params · needs about 30 MB of memory (estimate) · runs on cpu, browser, phone, mcu · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** A 4.1 MB quantised model that turns a prompt into a 3 to 8 word Title Case title in tens of milliseconds, with engines for Rust, C, Python, Wasm and a CLI.
- **Good at:** Extremely small and deterministic; around 25 MB of memory; runs in a browser tab.
- **Weak at:** English only; reads only about the first thousand characters; quality judged only by the author against his own earlier version.
- **Research note (no link, unverified):** Author reports v2 wins about two thirds of decided pairs against v1.5.
- **Links:** [Hugging Face](https://huggingface.co/Cyronius/titler) · [Repo](https://github.com/Cyronius/model-experiments) · [Home](https://cyronius.github.io/model-experiments/titler/)
- **Popularity:** 4 GitHub stars · 3 Hugging Face likes · 1,261 recent downloads · licence on record: apache-2.0

### dafilab chat-title-generator

**neural-model** · by Dafilab · 80M (flan-t5-small) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2025-06 · stale

- **What it does:** flan-t5-small fine-tuned on 10,000 examples for short chat titles using a 'short title:' prefix.
- **Good at:** Easy CPU deployment through Transformers.
- **Weak at:** Small training set; short-conversation focus.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Dafilab/chat-title-generator)
- **Family** (as declared on Hugging Face): fine-tuned from [google/flan-t5-small](https://huggingface.co/google/flan-t5-small)
- **Popularity:** 3 Hugging Face likes · 15 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Fine-tuned flan-t5-small model for generating short titles from chats.” [source](https://huggingface.co/Dafilab/chat-title-generator)

### Multilingual title and headline generators (sonoisa, gsarti it5, UBC-NLP AraT5)

**neural-model** · by community and university labs · 60M to 580M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-SA-4.0 (Japanese), Apache-2.0 (it5), mixed others · released 2022-03 · stale

- **What it does:** Title and headline generation for Japanese, Italian, Arabic and other languages.
- **Good at:** Language-specific options where English models fail.
- **Weak at:** 2022 vintage and uneven maintenance.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/sonoisa/t5-base-japanese-title-generation)
- **Popularity:** 4 Hugging Face likes · 388 recent downloads · licence on record: cc-by-sa-4.0

### Summarization-based headline models (PEGASUS-XSum, BART-XSum, Falconsai text_summarization)

**neural-model** · by Google, Meta and community · 60M to 570M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (bart-large-xsum), Apache-2.0 (Falconsai), pegasus-xsum undeclared · released 2022-03 · stale

- **What it does:** One-sentence summarisers that are often repurposed as headline generators; Mozilla keeps a distilbart-cnn mirror for its own pipeline.
- **Good at:** Mature, well-understood models with strong tooling.
- **Weak at:** Output is a sentence, not a short title; news-trained.
- **Research note (no link, unverified):** PEGASUS-XSum has about ninety thousand downloads, so it is still a standard reference model.
- **Links:** [Hugging Face](https://huggingface.co/google/pegasus-xsum)
- **Popularity:** 227 Hugging Face likes · 90,986 recent downloads

### T5 article and abstract title generators

**neural-model** · by community (fabiochiu, czearing, Callidior, pbmstrk and others) · 60M to 770M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: mixed: MIT (czearing), Apache-2.0 (Callidior), many undeclared · released 2022-05 · stale

- **What it does:** T5 and BERT2BERT models trained on Medium article titles, arXiv abstracts and news to propose a title from text.
- **Good at:** Established small baselines for article-style titles; t5-small variants run anywhere.
- **Weak at:** Not chat-oriented; training licences unclear; no updates since 2022 to 2023.
- **Research note (no link, unverified):** The Medium-trained t5-base and t5-small versions each have about ten likes and several hundred downloads, so they are used as starting points.
- **Links:** [Hugging Face](https://huggingface.co/fabiochiu/t5-small-medium-title-generation)
- **Popularity:** 10 Hugging Face likes · 193 recent downloads

## Where to watch

- huggingface.co/Mozilla
- github.com/mozilla/smart-tab-grouping
- Open WebUI and LibreChat title settings (issues)
- huggingface.co/LiquidAI and google gemma small models
- r/LocalLLaMA and r/OpenWebUI (not directly readable by)
