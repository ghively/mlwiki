# Bookmark and note auto-tagging

*Family: [How people use them (app-level categories)](README.md) · 19 entries · maturity: moving-fast · researched 2026-12-02*

Reads a saved link, note or file and proposes tags, summaries or categories automatically using a small LLM, an embedding model or a keyword algorithm.

**Uses:** Karakeep and Linkwarden bookmark tagging; Obsidian note tagging; File renaming and sorting; Topic discovery across a pile of saved pages

## State of play

Self-hosted bookmark managers moved to local-LLM tagging via Ollama or any OpenAI-compatible endpoint: Karakeep (AGPL) and Linkwarden (AGPL) both document it, while linkding has no AI tagging. In practice the failure modes are prompt-and-parser issues rather than model quality: runaway lists of 90 tags, prompt text echoed as tags, truncated prompts, thinking-model output leaking into tags, and tag starvation on short pages. Docs lean on mid-size instruct models (Karakeep's example is gemma3, Linkwarden's recommended phi3:mini). Classic methods remain useful beside or instead of LLMs: KeyBERT (embedding-based keyphrases), YAKE (statistics only), BERTopic (cluster plus c-TF-IDF) and NLI zero-shot classifiers. Obsidian has several small community plugins, many experimental with local servers. Karakeep docs currently show gemma3 for text tagging, llava for images and embeddinggemma (768-dim) for embeddings through Ollama; they warn changing the embedding model requires re-embedding all bookmarks, that localhost is unreachable from inside the container, and that models like gpt-oss may need the OpenAI-compatible endpoint or INFERENCE_OUTPUT_SCHEMA=plain.

## What's still missing

No open, tiny, controlled-vocabulary tagger exists that reliably respects a user's existing tag set; every app solves it with prompt engineering. The research did not find a maintained open tag-generation model newer than 2023.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AI File Sorter](#ai-file-sorter) | tool-app | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | open source (licence not read) | active |
| [all-MiniLM-L6-v2](#all-minilm-l6-v2) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, browser, phone | Apache-2.0 | maintained |
| [bart-large-mnli and DeBERTa-v3 zero-shot classifiers](#bart-large-mnli-and-deberta-v3-zero-shot-classifiers) | neural-model | 0.9 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [BERTopic](#bertopic) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [DeBERTa-v3 zero-shot (MoritzLaurer)](#deberta-v3-zero-shot-moritzlaurer) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Gemma 3 (4B) as Karakeep text model](#gemma-3-4b-as-karakeep-text-model) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | Gemma terms of use (gated on Hugging Face) | maintained |
| [GLiClass (knowledgator)](#gliclass-knowledgator) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [GLiNER](#gliner) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Karakeep (formerly Hoarder)](#karakeep-formerly-hoarder) | tool-app | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | AGPL-3.0 | active |
| [KeyBERT](#keybert) | library | 0.2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [linkding](#linkding) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Linkwarden local AI tagging](#linkwarden-local-ai-tagging) | tool-app | 2.3 GB | ≤16 GB | cpu, nvidia, amd, apple | AGPL-3.0 | active |
| [Obsidian Auto Classifier](#obsidian-auto-classifier) | tool-app | ? | ? | cpu | MIT | maintained |
| [Obsidian Smart Connections](#obsidian-smart-connections) | tool-app | 0.2 GB | ≤16 GB | cpu | Smart Plugins License (source available, restricts general-purpose competing Obsidian offerings) | active |
| [WD14 taggers (wd-swinv2, wd-eva02-large, wd-vit v3)](#wd14-taggers-wd-swinv2-wd-eva02-large-wd-vit-v3) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [YAKE](#yake) | classical-method | <1 MB | ≤16 GB | cpu, mcu | not stated on the repo page read (check LICENSE) | maintained |
| [KBIR keyphrase extraction (ml6team)](#kbir-keyphrase-extraction-ml6team) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [Phi-3 mini 4k (as Linkwarden model)](#phi-3-mini-4k-as-linkwarden-model) | neural-model | 2.3 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT (model card licence not re-read) | superseded |
| [t5-base-tag-generation](#t5-base-tag-generation) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### AI File Sorter

**tool-app** · by community (hyperfield) · n/a (local vision and text models or your API key) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: open source (licence not read) · released 2024 · active

- **What it does:** Desktop app for Windows, macOS and Linux that uses local models to categorise files into folders and suggest clearer names for images, documents and audio or video, with preview, dry-run and undo.
- **Good at:** Safe review table and undo; works fully on-device.
- **Weak at:** Photo place names send rounded GPS coordinates to OpenStreetMap's Nominatim if enabled.
- **What people say:** Users value that it sorts files with local LLMs and runs fully offline. One bug report says the app closed unexpectedly partway through sorting a large folder.
- **Links:** [Repo](https://github.com/hyperfield/ai-file-sorter)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47338458) · [2](https://news.ycombinator.com/item?id=46023138) · [3](https://github.com/hyperfield/ai-file-sorter/issues/3)
- **Popularity:** 1,947 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “AI File Sorter is a cross-platform desktop application that uses AI to organize files and suggest cleaner, more consistent names for images, documents, and supported audio/video files.” “AI File Sorter helps tidy up cluttered folders such as Downloads, external drives, or NAS storage by grouping files based on their names, file types, folder context, and past sorting results.” [source](https://github.com/hyperfield/ai-file-sorter)
- **Discussions that name it:** [1](https://github.com/hyperfield/ai-file-sorter/issues/5) · [2](https://github.com/hyperfield/ai-file-sorter/issues/10)

### all-MiniLM-L6-v2

**neural-model** · by sentence-transformers · 22.7M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, browser, phone · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** The default small sentence embedding model for nearest-neighbour tagging, clustering and keyword ranking in KeyBERT and BERTopic.
- **Good at:** Tiny, fast, runs anywhere.
- **Weak at:** English; 384-dimension embeddings with a short context window.
- **What people say:** Used as a small, edge-friendly embedding model: one developer swapped it in for a larger encoder in a banking-intent test and it still held up well. Its 512-token window is a known limit that users plan chunking around.
- **Links:** [Hugging Face](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- **Family** (as declared on Hugging Face): quantized from [nreimers/MiniLM-L6-H384-uncased](https://huggingface.co/nreimers/MiniLM-L6-H384-uncased); others here built on it: [Xenova all-MiniLM-L6-v2 (ONNX)](../ecosystems-hubs-catalogs/browser-runtimes-webllm-transformers-js-litert-lm.md#xenova-all-minilm-l6-v2-onnx)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49886037) · [2](https://news.ycombinator.com/item?id=49739903)
- **Popularity:** 5,856 Hugging Face likes · 156,551,592 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This is a sentence-transformers model: It maps sentences & paragraphs to a 384 dimensional dense vector space and can be used for tasks like clustering or semantic search.” [source](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Our model is intended to be used as a sentence and short paragraph encoder.” “The sentence vector may be used for information retrieval, clustering or sentence similarity tasks.” [source](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “By default, input text longer than 256 word pieces is truncated.” [source](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49833068)

### bart-large-mnli and DeBERTa-v3 zero-shot classifiers

**neural-model** · by Meta (BART) and MoritzLaurer (DeBERTa) · 407M (BART-large-MNLI) and 435M (DeBERTa-v3-large zeroshot v2.0) params · needs about 0.9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2019 (BART MNLI) and 2024-04 (DeBERTa zeroshot v2.0) · maintained

- **What it does:** Natural-language-inference models used for zero-shot classification: you give candidate tag labels and get a score per label with no fine-tuning.
- **Good at:** Assign items to a fixed tag list without training; far smaller than an LLM.
- **Weak at:** One forward pass per candidate label, so large tag lists are slow; English-centric.
- **Research note (no link, unverified):** Very widely downloaded on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/facebook/bart-large-mnli)
- **Popularity:** 1,633 Hugging Face likes · 3,525,699 recent downloads · licence on record: mit

### BERTopic

**library** · by community (Maarten Grootendorst) · n/a (sentence embeddings, UMAP, HDBSCAN, c-TF-IDF) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · maintained

- **What it does:** Topic modelling that embeds documents, clusters them and labels clusters with c-TF-IDF keywords; modular so each step can be swapped, including LLM labelling.
- **Good at:** Discovering a tag vocabulary across hundreds of saved pages.
- **Weak at:** Needs enough documents; topics, not per-item tags.
- **What people say:** Practitioners like BERTopic as a clustering step inside a larger NLP pipeline, for example clustering documents and then running an LLM on representative ones. One commenter called it a great library to use.
- **Links:** [Repo](https://github.com/MaartenGr/BERTopic)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46571881) · [2](https://news.ycombinator.com/item?id=42755351)
- **Popularity:** 7,996 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “By default, the main steps for topic modeling with BERTopic are sentence-transformers, UMAP, HDBSCAN, and c-TF-IDF run in sequence.” [source](https://github.com/MaartenGr/BERTopic)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40114914)

### DeBERTa-v3 zero-shot (MoritzLaurer)

**neural-model** · by community (Moritz Laurer) · xsmall to large params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-03 · maintained

- **What it does:** NLI-trained zero-shot classifiers (xsmall, base, large; mDeBERTa for many languages; bge-m3-zeroshot for 8k context) that are the usual drop-in replacement for bart-large-mnli.
- **Good at:** Smaller and better than bart-large-mnli by most accounts.
- **Weak at:** One forward pass per label so slow with many labels.
- **Research note (no link, unverified):** Listing and model card only.
- **Links:** [Hugging Face](https://huggingface.co/MoritzLaurer/deberta-v3-large-zeroshot-v2.0)
- **Family** (as declared on Hugging Face): quantized from [microsoft/deberta-v3-large](https://huggingface.co/microsoft/deberta-v3-large)
- **Popularity:** 146 Hugging Face likes · 235,617 recent downloads · licence on record: mit

### Gemma 3 (4B) as Karakeep text model

**neural-model** · by Google · 4B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Gemma terms of use (gated on Hugging Face) · released 2025-03 · maintained

- **What it does:** Instruction-tuned multimodal small model used as the documented example text model for Karakeep via Ollama.
- **Good at:** Reasonable tags and summaries at 3 GB.
- **Weak at:** Gated Gemma licence; newer Gemma 4 and Qwen3.5 models are replacing it.
- **What people say:** A Karakeep user hit bad tags with Gemma 4 26B A4B and DeepSeek R1 8B alike, pointing at the prompt, not the model.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3-4b-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-3-4b-pt](https://huggingface.co/google/gemma-3-4b-pt); others here built on it: [NetraEmbed](../retrieval-embeddings/visual-document-retrieval.md#netraembed), [Nemotron Content Safety Reasoning 4B](../agents-safety/safety-and-content-moderation-guards.md#nemotron-content-safety-reasoning-4b), [gemma-3-4b-it-shell-risk (QLoRA adapter)](../agents-safety/shell-command-risk-classification.md#gemma-3-4b-it-shell-risk-qlora-adapter)
- **Discussion:** [1](https://github.com/karakeep-app/karakeep/issues/3107)
- **Popularity:** 1,730 Hugging Face likes · 1,037,991 recent downloads · licence on record: gemma

### GLiClass (knowledgator)

**neural-model** · by Knowledgator · edge to large (tens of M to ~0.4B) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-07 · active

- **What it does:** Zero-shot text classification family (edge, small, base, large, multilingual mini, v4-edge 2026-10) that scores arbitrary label sets in one pass, much faster than NLI zero-shot models.
- **Good at:** Tagging against your own label list on CPU.
- **Weak at:** Needs your own labels; open-ended tag generation still needs an LLM.
- **What people say:** Users call it performant and a useful foundation for zero-shot classification, though one notes its results are not in the same range as the Terra-level model it is compared against.
- **Links:** [Hugging Face](https://huggingface.co/knowledgator/gliclass-v4-edge)
- **Family** (as declared on Hugging Face): quantized from [microsoft/deberta-v3-large](https://huggingface.co/microsoft/deberta-v3-large)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49721925) · [2](https://news.ycombinator.com/item?id=49725988)
- **Popularity:** 32 Hugging Face likes · 3,661 recent downloads · licence on record: apache-2.0

### GLiNER

**neural-model** · by Urchade Zaratiana · small to large (~0.1-0.45B) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024 · active

- **What it does:** Zero-shot named-entity recognition: give it label names and it extracts matching spans; includes a multilingual PII variant.
- **Good at:** Extracting people, places or custom entities as tags with a tiny CPU model.
- **Weak at:** Spans only, not summaries.
- **What people say:** Users run GLiNER 2.5 for tagging news articles after a short fine-tune on labeled articles, and deploy it on CPU. Others say the 2-series covers much of what a commercial classifier does, though it lacks the flashy demos.
- **Links:** [Hugging Face](https://huggingface.co/urchade/gliner_multi-v2.1)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50264803) · [2](https://news.ycombinator.com/item?id=49796048) · [3](https://news.ycombinator.com/item?id=50025059)
- **Popularity:** 175 Hugging Face likes · 30,450 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “GLiNER is a Named Entity Recognition (NER) model capable of identifying any entity type using a bidirectional transformer encoder (BERT-like).” [source](https://huggingface.co/urchade/gliner_multi-v2.1)

### Karakeep (formerly Hoarder)

**tool-app** · by Localhost Labs · n/a (uses an Ollama or OpenAI-compatible model) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: AGPL-3.0 · released 2024 · active

- **What it does:** Self-hostable bookmark, note, image and PDF hoarder that uses an LLM for automatic tagging and summaries and OCR for images; INFERENCE_TEXT_MODEL and INFERENCE_IMAGE_MODEL select models, with docs examples gemma3 for text, llava for images and embeddinggemma for embeddings.
- **Good at:** Most popular self-hosted AI-tagging bookmark manager; works with a 2-4B local model.
- **Weak at:** Issues show prompt text leaking into tags, 90-plus runaway tag lists, thinking-model tags and think blocks in summaries, truncated Ollama prompts, and timeouts on slow hardware.
- **What people say:** A reporter running Gemma 4 26B and DeepSeek R1 8B saw the same bad tags from both and blamed the prompt and parsing rather than the model; maintainers had not yet replied. Users ask for Ollama think-off controls.
- **Links:** [Repo](https://github.com/karakeep-app/karakeep) · [Home](https://docs.karakeep.com/configuration/different-ai-providers)
- **Discussion:** [1](https://github.com/karakeep-app/karakeep/issues/3107) · [2](https://github.com/karakeep-app/karakeep/issues?q=is%3Aissue+tagging+ollama)
- **Popularity:** 31,017 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50408625) · [2](https://news.ycombinator.com/item?id=50384364)

### KeyBERT

**library** · by community (Maarten Grootendorst) · uses any sentence-transformers model, such as all-MiniLM-L6-v2 (22.7M) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · maintained

- **What it does:** Keyphrase extraction by embedding the document and candidate n-grams and ranking by cosine similarity, with MMR and Max-Sum diversification; KeyLLM variant adds LLM-based extraction.
- **Good at:** Fast, no LLM, produces tag candidates deterministically.
- **Weak at:** Returns extracted phrases, not a controlled vocabulary.
- **What people say:** One commenter suggested KeyBERT as a zero-shot way to categorise unlabeled text, before reaching for a hosted LLM API.
- **Links:** [Repo](https://github.com/MaartenGr/KeyBERT)
- **Discussion:** [1](https://news.ycombinator.com/item?id=35281972)
- **Popularity:** 4,225 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/MaartenGr/KeyBERT/issues/108) · [2](https://github.com/MaartenGr/KeyBERT/issues/187)

### linkding

**tool-app** · by community (Sascha Ißbrücker) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · active

- **What it does:** Minimal self-hosted bookmark manager with manual tags; the repo page lists no built-in AI tagging.
- **Good at:** Fast, minimal, easy to run.
- **Weak at:** No auto-tagging in core; people bolt on external scripts.
- **What people say:** People run it as a lightweight self-hosted bookmark manager and pair it with the SingleFile extension for page archiving, often in place of heavier tools like ArchiveBox. One user reported a Docker install stuck in a boot loop after an update.
- **Links:** [Repo](https://github.com/sissbruecker/linkding)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50344459) · [2](https://news.ycombinator.com/item?id=50340121) · [3](https://github.com/sissbruecker/linkding/issues/1193)
- **Popularity:** 11,494 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50351311)

### Linkwarden local AI tagging

**tool-app** · by Linkwarden · n/a (phi3:mini-4k suggested) params · needs about 2.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: AGPL-3.0 · released 2024 · active

- **What it does:** Optional AI worker that tags links from their content using Ollama (OLLAMA_MODEL, suggested phi3:mini-4k) or an OpenAI-compatible endpoint, with custom prompts that must request a JSON array of tags.
- **Good at:** Lightweight model is enough; predefined and existing-tag prompts keep vocabulary consistent.
- **Weak at:** Replies that are not a JSON array are discarded; docs do not say which non-Ollama local servers work.
- **What people say:** One commenter objected that the AI tagging worker only speaks the Ollama API rather than an OpenAI-compatible endpoint, calling that a poor choice. The maintainer lists optional local AI tagging among the self-hosted features.
- **Links:** [Repo](https://github.com/linkwarden/linkwarden) · [Home](https://docs.linkwarden.app/self-hosting/ai-worker)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43867643) · [2](https://news.ycombinator.com/item?id=43857926)
- **Popularity:** 20,602 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Linkwarden is a self-hosted, open-source collaborative bookmark manager to collect, read, annotate, and fully preserve what matters, all in one place.” [source](https://github.com/linkwarden/linkwarden)

### Obsidian Auto Classifier

**tool-app** · by community (HyeonseoNam) · memory need unknown · runs on cpu · licence: MIT · released 2024 · maintained

- **What it does:** Obsidian plugin that suggests tags by analysing a note's title, frontmatter, content or selection against the vault's tags using OpenAI-compatible APIs or the Jina Classifier; local Ollama and LocalAI endpoints are supported but marked experimental.
- **Good at:** Reuses existing vault tags.
- **Weak at:** Local servers are experimental.
- **Research note (no link, unverified):** Small community plugin (about 136 stars).
- **Links:** [Repo](https://github.com/HyeonseoNam/auto-classifier)
- **Popularity:** 136 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Auto Classifier is an Obsidian plugin that helps you automatically classify tags in your notes using either OpenAI-compatible APIs (ChatGPT, Ollama, LocalAI, etc.) or Jina AI Classifier.” [source](https://github.com/HyeonseoNam/auto-classifier)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “However, support for these engines is experimental and full compatibility or stability is not guaranteed.” [source](https://github.com/HyeonseoNam/auto-classifier)
- **Discussions that name it:** [1](https://github.com/HyeonseoNam/auto-classifier/issues/15) · [2](https://github.com/HyeonseoNam/auto-classifier/issues/39) · [3](https://github.com/HyeonseoNam/auto-classifier/issues/34)

### Obsidian Smart Connections

**tool-app** · by community (Brian Petro) · ships a small local embedding model params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Smart Plugins License (source available, restricts general-purpose competing Obsidian offerings) · released 2023 · active

- **What it does:** Obsidian plugin that surfaces related notes and semantic lookup using local embeddings by default, which is the building block people use to suggest links and tags.
- **Good at:** Local embeddings that just work; the plugin has about 5.6k stars.
- **Weak at:** Not a tagger by itself; custom licence.
- **What people say:** Users praise Smart Connections for indexing notes with local embeddings and enabling RAG chat over a vault. Complaints include weak results on multilingual vaults and embeddings being rebuilt repeatedly when the vault syncs through Dropbox.
- **Links:** [Repo](https://github.com/brianpetro/obsidian-smart-connections)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42990343) · [2](https://news.ycombinator.com/item?id=39373501) · [3](https://github.com/brianpetro/obsidian-smart-connections/issues/496)
- **Popularity:** 5,593 GitHub stars
- **Discussions that name it:** [1](https://github.com/brianpetro/obsidian-smart-connections/issues/13) · [2](https://github.com/brianpetro/obsidian-smart-connections/issues/32)

### WD14 taggers (wd-swinv2, wd-eva02-large, wd-vit v3)

**neural-model** · by SmilingWolf · ~0.1-0.3B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-03 · maintained

- **What it does:** Image taggers that output booru-style tags (characters, attributes, rating) and are the standard auto-tagger for anime and illustration collections and dataset captioning.
- **Good at:** Fast per-image tags with no LLM.
- **Weak at:** Booru vocabulary only; weak on photos.
- **What people say:** Cited as a standard way to tag images with these models, via a ComfyUI node that wraps them.
- **Links:** [Hugging Face](https://huggingface.co/SmilingWolf/wd-swinv2-tagger-v3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42711693)
- **Popularity:** 102 Hugging Face likes · 432,513 recent downloads · licence on record: apache-2.0

### YAKE

**classical-method** · by INESC TEC (LIAAD) · needs about <1 MB of memory (estimate) · runs on cpu, mcu · licence: not stated on the repo page read (check LICENSE) · released 2018 · maintained

- **What it does:** Unsupervised keyword extraction from statistical features of a single document, with no training data or dictionaries; ECIR 2018 best short paper.
- **Good at:** Zero model, zero GPU, language-independent.
- **Weak at:** Surface statistics only, no meaning; quality varies by domain.
- **What people say:** A GitHub user asked whether YAKE handles Chinese words, which is the only practitioner question about it in these comments.
- **Links:** [Repo](https://github.com/LIAAD/yake)
- **Discussion:** [1](https://github.com/INESCTEC/yake/issues/40)
- **Popularity:** 1,895 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “YAKE! is a lightweight unsupervised automatic keyword extraction method that uses text statistical features to select the most important keywords from a document.” [source](https://github.com/LIAAD/yake)
- **Discussions that name it:** [1](https://github.com/INESCTEC/yake/issues/75)

### KBIR keyphrase extraction (ml6team)

**neural-model** · by ml6team · RoBERTa-base size (about 125M) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · stale

- **What it does:** Token-classification model fine-tuned on the Inspec dataset to pull keyphrases from English abstracts.
- **Good at:** Small supervised extractor.
- **Weak at:** Trained on scientific abstracts; last updated 2023.
- **What people say:** One thread reports a postprocess TypeError after a transformers update renamed the model_outputs argument, and a replacement function fixes it. Users ask how to get more keyphrases from the pipeline, and one asks why the hidden states have 25 layers rather than 24.
- **Links:** [Hugging Face](https://huggingface.co/ml6team/keyphrase-extraction-kbir-inspec)
- **Discussion:** [1](https://huggingface.co/ml6team/keyphrase-extraction-kbir-inspec/discussions/3) · [2](https://huggingface.co/ml6team/keyphrase-extraction-kbir-inspec/discussions/6) · [3](https://huggingface.co/ml6team/keyphrase-extraction-kbir-inspec/discussions/4)
- **Popularity:** 134 Hugging Face likes · 83,699 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “KBIR or Keyphrase Boundary Infilling with Replacement is a pre-trained model which utilizes a multi-task learning setup for optimizing a combined loss of Masked Language Modeling (MLM), Keyphrase Boundary Infilling (KBI) and Keyphrase Replacement Classification (KRC).” [source](https://huggingface.co/ml6team/keyphrase-extraction-kbir-inspec)

### Phi-3 mini 4k (as Linkwarden model)

**neural-model** · by Microsoft · 3.8B params · needs about 2.3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT (model card licence not re-read) · released 2024-04 · superseded

- **What it does:** Lightweight model Linkwarden's docs suggest for its Ollama tagging worker.
- **Good at:** Small and sufficient for tag lists.
- **Weak at:** Older; superseded by Phi-4-mini, Qwen3 and Gemma 3/4 class models.
- **What people say:** One commenter says Phi-3 mini runs on a CPU but is not yet good enough for most on-device uses. Another notes that Phi models have leaned on synthetic training data, and a third describes running it through a local OpenAI-compatible server as a drop-in for Ollama.
- **Links:** [Home](https://docs.linkwarden.app/self-hosting/ai-worker)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40644046) · [2](https://news.ycombinator.com/item?id=41048541) · [3](https://news.ycombinator.com/item?id=45145747)

### t5-base-tag-generation

**neural-model** · by community (fabiochiu) · 223M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-08 · stale

- **What it does:** T5 fine-tune that generates comma-separated tags from article text; five million Hub downloads.
- **Good at:** Tiny generator for article tags on CPU.
- **Weak at:** English article text; no update since 2023.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/fabiochiu/t5-base-tag-generation)
- **Popularity:** 54 Hugging Face likes · 88,961 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This model is t5-base fine-tuned on the 190k Medium Articles dataset for predicting article tags using the article textual content as input.” [source](https://huggingface.co/fabiochiu/t5-base-tag-generation)

## Where to watch

- github.com/karakeep-app/karakeep
- github.com/linkwarden/linkwarden
- Obsidian community plugin list (tagging category)
- github.com/MaartenGr (KeyBERT, BERTopic)
