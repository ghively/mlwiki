# Claim extraction

*Family: [Documents & text](README.md) · 11 entries · maturity: early · researched 2026-12-02*

Splits text into short, self-contained factual statements (atomic claims) or flags which sentences are worth fact-checking, so each can be verified separately.

**Uses:** fact-checking pipelines; scoring long LLM answers claim by claim; retrieval units for RAG (propositions); news and political-speech monitoring; structured extraction with source spans

## State of play

Claim extraction mostly lives as a first stage inside larger factuality pipelines (FActScore, VeriScore, VeriFastScore) that were built with API models and later released fine-tuned open extractors. The open pieces that people can actually run are a Mistral-7B-based VeriScore extractor, an 8B VeriFastScore model that merges extraction and verification, the 0.8B Dense X propositionizer, and a long tail of check-worthiness classifiers derived from ClaimBuster-style data. General small LLMs and encoder extractors (Qwen3, GLiNER2, NuExtract, LangExtract with Ollama) are the pragmatic route when no dedicated model exists. Documentation is thin: several recent community claim-extraction checkpoints have empty model cards, and the best-known extractors have unclear licences. Academic work shows a real trade-off between over-splitting (FActScore style) and dropping context (VeriScore style).

## What's still missing

No small open model with a clear permissive licence, a real model card and reproducible training data for decontextualised atomic claim extraction; Claimify-style extractors are described in papers without released weights. Reddit and fact-checker community threads could not be read in this run.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [FActScore atomic-fact pipeline](#factscore-atomic-fact-pipeline) | library | 5 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [LangExtract](#langextract) | library | 2 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [NuExtract (tiny, 2.0-2B and 3)](#nuextract-tiny-20-2b-and-3) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple | MIT (tiny and 2.0-2B); Apache-2.0 (NuExtract3) | active |
| [spaCy sentence segmentation plus rules](#spacy-sentence-segmentation-plus-rules) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [VeriFastScore](#verifastscore) | neural-model | 5.5 GB | ≤16 GB | nvidia, apple, cpu | apache-2.0 declared on the Hub (check base model terms) | maintained |
| [VeriScore claim extractor (mistral_based_claim_extractor)](#veriscore-claim-extractor-mistral_based_claim_extractor) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | VeriScore code Apache-2.0; the Hub repo declares no licence | maintained |
| [ClaimBuster-style check-worthiness classifiers](#claimbuster-style-check-worthiness-classifiers) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia, apple, browser | mostly MIT or Apache-2.0; some undeclared | stale |
| [Decontextualizer (T5-3B)](#decontextualizer-t5-3b) | neural-model | 3.5 GB | ≤16 GB | nvidia, cpu, apple | not declared on the Hub | stale |
| [Propositionizer (Dense X Retrieval)](#propositionizer-dense-x-retrieval) | neural-model | 1.7 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | stale |
| [Qwen3 small claim-extraction fine-tunes (ezstance)](#qwen3-small-claim-extraction-fine-tunes-ezstance) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, apple | not declared on the Hub (Qwen3 base is Apache-2.0) | stale |
| [Sami92 XLM-R-Large ClaimDetection](#sami92-xlm-r-large-claimdetection) | neural-model | 1.2 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 | stale |

## Entries

### FActScore atomic-fact pipeline

**library** · by Sewon Min et al. · n/a (needs an LLM; open-weights option documented) params · needs about 5 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-05 · maintained

- **What it does:** Original package that splits generated text into atomic facts and checks each against a knowledge source. The default setup used API models; local open-weights variants are possible.
- **Good at:** The reference definition of atomic-fact decomposition that later tools copy.
- **Weak at:** Default path calls hosted models; decomposition tends to over-split; heavy retrieval setup.
- **What people say:** Users report setup friction: a missing enwiki data file, a FileNotFoundError for demons.json when using a custom knowledge base, and requests to run it with Llama from Hugging Face instead of an OpenAI key. One user says the ChatGPT-based atomic fact generator sometimes refuses when the generated bio contains toxic content.
- **Links:** [Repo](https://github.com/shmsw25/FActScore)
- **Discussion:** [1](https://github.com/shmsw25/FActScore/issues/44) · [2](https://github.com/shmsw25/FActScore/issues/34) · [3](https://github.com/shmsw25/FActScore/issues/28) · [4](https://github.com/shmsw25/FActScore/issues/30) · [5](https://github.com/shmsw25/FActScore/issues/53)
- **Popularity:** 465 GitHub stars · licence on record: MIT

### LangExtract

**library** · by Google · n/a (works with any LLM; Ollama built in) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Python library that extracts structured items from long text with few-shot examples and maps every extraction back to its exact source span; supports local models through Ollama.
- **Good at:** Claim-like extraction with source grounding and an HTML review view; swap models freely.
- **Weak at:** Quality depends entirely on the model you plug in; a 2B local model will miss claims; originally designed around Gemini.
- **What people say:** HN launch thread asked about Qwen3 and other open models; the reply pointed to the built-in Ollama provider. The tracker has many PRs on Ollama routing, so local use is real but still being polished.
- **Links:** [Repo](https://github.com/google/langextract)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44735059) · [2](https://github.com/google/langextract/issues/116)
- **Popularity:** 39,450 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46234442) · [2](https://news.ycombinator.com/item?id=45062258)

### NuExtract (tiny, 2.0-2B and 3)

**neural-model** · by NuMind · 0.5B (tiny) to 2B (2.0-2B); NuExtract3 larger params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (tiny and 2.0-2B); Apache-2.0 (NuExtract3) · released 2024-05 · active

- **What it does:** Small LLMs fine-tuned to fill a JSON template from text, usable to pull claims, quotes and attributes into a fixed schema.
- **Good at:** Template-driven extraction on small hardware with GGUF and quantised builds available.
- **Weak at:** Not claim-specific; you design the schema and handle decontextualisation yourself.
- **What people say:** One user running NuExtract locally to OCR bank statements with no fixed layout found it much better than Tesseract or a generic vision model, and it ran well on a single RTX 4090, though NuMind's hosted API was reportedly about a third of the cost. NuMind's CEO says the models are meant to be fine-tuned to be really useful, and GitHub users have asked about handling multiple document types with different templates and about which languages are supported.
- **Links:** [Hugging Face](https://huggingface.co/numind/NuExtract-tiny) · [Repo](https://github.com/numindai/nuextract)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen1.5-0.5B](https://huggingface.co/Qwen/Qwen1.5-0.5B); superseded by [NuExtract (tiny 0.5B, NuExtract3 4.5B)](../agents-safety/memory-extraction-and-query-expansion.md#nuextract-tiny-05b-nuextract3-45b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49290410) · [2](https://news.ycombinator.com/item?id=40884554) · [3](https://github.com/numindai/nuextract/issues/5) · [4](https://github.com/numindai/nuextract/issues/1)
- **Popularity:** 276 GitHub stars · 45 Hugging Face likes · 18,415 recent downloads · licence on record: mit

### spaCy sentence segmentation plus rules

**classical-method** · by Explosion · n/a (en_core_web_sm about 12M) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014-07 · active

- **What it does:** Rule and parser based sentence splitting plus simple filters (numbers, named entities, verbs) as a cheap first claim-candidate generator; VeriScore itself uses spaCy for sentence segmentation.
- **Good at:** Deterministic, free preprocessing that cuts LLM cost before extraction.
- **Weak at:** Cannot rewrite or decontextualise; misses claims split across sentences.
- **What people say:** A master issue thread collects reports that spaCy's pre-trained model predictions are often inaccurate or problematic. Users who rely on the bundled models should expect to check their outputs.
- **Links:** [Repo](https://github.com/explosion/spaCy)
- **Discussion:** [1](https://github.com/explosion/spaCy/issues/3052)
- **Popularity:** 34,112 GitHub stars · licence on record: MIT

### VeriFastScore

**neural-model** · by Rishanth Rajendhran et al. · 8B (Llama-3.1-8B class) params · needs about 5.5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: apache-2.0 declared on the Hub (check base model terms) · released 2025-05 · maintained

- **What it does:** Single model that extracts claims and checks them against retrieved evidence in one pass, built to remove the multi-minute multi-stage cost of FActScore-style pipelines.
- **Good at:** Fast factuality scoring of long answers when you already have evidence snippets.
- **Weak at:** Research code, small user base; still needs an evidence source; 8B model needs 4-bit quantisation to be comfortable on 8 GB cards.
- **Research note (no link, unverified):** Presented in the paper as a speed fix for pipelines that can take on the order of 100 seconds per response; no independent practitioner threads read.
- **Links:** [Hugging Face](https://huggingface.co/rishanthrajendhran/VeriFastScore) · [Repo](https://github.com/RishanthRajendhran/VeriFastScore) · [Paper](https://arxiv.org/html/2505.16973v1)
- **Family** (as declared on Hugging Face): fine-tuned from [meta-llama/Llama-3.1-8B-Instruct](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct)
- **Popularity:** 3 GitHub stars · 1 Hugging Face likes · 86 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “VeriFastScore is a factuality evaluation model designed for long-form LLM outputs.” “It jointly extracts and verifies factual claims in a single model pass, providing a faster alternative to pipeline-based evaluators like VeriScore.” “This is a fine-tuned LLaMA 3.1 8B Instruct model trained to extract and verify factual claims in long-form text, given associated retrieved evidence.” [source](https://huggingface.co/rishanthrajendhran/VeriFastScore)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Can be used to score factuality in evaluation pipelines (e.g., RLHF supervision), dataset filtering, or system-level benchmarking of LLM factuality.” [source](https://huggingface.co/rishanthrajendhran/VeriFastScore)

### VeriScore claim extractor (mistral_based_claim_extractor)

**neural-model** · by Yixiao Song et al. (UMass / VeriScore) · 7B (Mistral-based) params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: VeriScore code Apache-2.0; the Hub repo declares no licence · released 2024-05 · maintained

- **What it does:** Fine-tuned extractor that pulls verifiable claims from a response, with the full response included in the prompt so claims are decontextualised; trained on GPT-4-distilled decompositions. Part of the VeriScore pipeline (extraction, evidence retrieval, verification).
- **Good at:** Open, local claim extraction focused on verifiable statements instead of every atomic fact.
- **Weak at:** Needs Unsloth for local inference per the repo; the surrounding pipeline expects a Serper search key for evidence; research comparisons note it can omit context.
- **What people say:** The comments are mostly about setup and replication rather than output quality. One user hit dependency version conflicts when running the fine-tuned Mistral extractor and Llama verifier through Unsloth, and another asked for access to the long-form datasets (LongFact, FreshBooks) used in the paper for replication.
- **Links:** [Hugging Face](https://huggingface.co/SYX/mistral_based_claim_extractor) · [Repo](https://github.com/Yixiao-Song/VeriScore) · [Paper](https://arxiv.org/pdf/2406.19276)
- **Family** (as declared on Hugging Face): adapter on [unsloth/mistral-7b-instruct-v0.2-bnb-4bit](https://huggingface.co/unsloth/mistral-7b-instruct-v0.2-bnb-4bit)
- **Discussion:** [1](https://github.com/Yixiao-Song/VeriScore/issues/2) · [2](https://github.com/Yixiao-Song/VeriScore/issues/3)
- **Popularity:** 41 GitHub stars · 2 Hugging Face likes · 27 recent downloads · licence on record: Apache-2.0

### ClaimBuster-style check-worthiness classifiers

**neural-model** · by community fine-tunes (Nithiwat, yevhenkost, whispAI and others) · 14M (TinyBERT) to 280M (mDeBERTa-base) params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: mostly MIT or Apache-2.0; some undeclared · released 2022-10 · stale

- **What it does:** Sentence classifiers trained on ClaimBuster and CLEF CheckThat style labels that say whether a sentence is a check-worthy factual claim.
- **Good at:** Cheap first filter before running an extractor or verifier; TinyBERT version is CPU-trivial.
- **Weak at:** Only a yes or no per sentence, no claim rewriting; domain shifts between political speech and other text.
- **Research note (no link, unverified):** The mDeBERTa claim-detection checkpoint is the most downloaded in this niche, showing it is used as a stock filter; no forum threads read.
- **Links:** [Hugging Face](https://huggingface.co/Nithiwat/mdeberta-v3-base_claim-detection)
- **Popularity:** 1 Hugging Face likes · 9,647 recent downloads · licence on record: mit

### Decontextualizer (T5-3B)

**neural-model** · by Eunsol Choi group and collaborators (Gao et al. checkpoint) · 3B params · needs about 3.5 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: not declared on the Hub · released 2023-03 · stale

- **What it does:** Rewrites a sentence so it stands alone by resolving references and adding missing context from the paragraph, a key step for making claims verifiable.
- **Good at:** Decontextualisation as a separate, reusable step.
- **Weak at:** Undeclared licence, tiny download count, 3B for a single rewrite step.
- **Research note (no link, unverified):** No practitioner thread read; a 7B Llama version from another author also exists on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/gaotianyu1350/decontextualizer-t5-3b)
- **Popularity:** 1 Hugging Face likes · 16 recent downloads

### Propositionizer (Dense X Retrieval)

**neural-model** · by Tong Chen et al. (UW) · 0.78B (Flan-T5-large); mT5-small multilingual variant 0.3B params · needs about 1.7 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2023-11 · stale

- **What it does:** Seq2seq model that rewrites a passage into a JSON list of self-contained propositions with pronouns resolved, intended as the retrieval unit for RAG.
- **Good at:** Turning encyclopedic passages into clean standalone statements; GGUF and ONNX conversions exist.
- **Weak at:** Trained on Wikipedia-style text; drops nuance on informal or argumentative text; needs title and section as input.
- **Research note (no link, unverified):** Moderate download counts and conversions to GGUF and Transformers.js by the community show real use for RAG chunking; a multilingual mT5-small port appeared in 2026.
- **Links:** [Hugging Face](https://huggingface.co/chentong00/propositionizer-wiki-flan-t5-large) · [Paper](https://arxiv.org/abs/2312.06648)
- **Popularity:** 54 Hugging Face likes · 1,548 recent downloads · licence on record: apache-2.0

### Qwen3 small claim-extraction fine-tunes (ezstance)

**neural-model** · by bendavidsteel (community) · 0.6B and 1.7B (Qwen3) params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: not declared on the Hub (Qwen3 base is Apache-2.0) · released 2025-07 · stale

- **What it does:** Qwen3 fine-tunes that extract claims or stance targets from social-media-style text, trained on stance datasets.
- **Good at:** Shows a 0.6B model can be tuned to a narrow claim-extraction task.
- **Weak at:** Narrow training data, no model card detail, small download counts.
- **Research note (no link, unverified):** No practitioner thread read.
- **Links:** [Hugging Face](https://huggingface.co/bendavidsteel/Qwen3-0.6B-claim-extraction-ezstance)
- **Family** (as declared on Hugging Face): adapter on [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Popularity:** 62 recent downloads

### Sami92 XLM-R-Large ClaimDetection

**neural-model** · by Sami92 · 0.56B (XLM-R-large) params · needs about 1.2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 · released 2024-08 · stale

- **What it does:** Multilingual claim-detection classifier built for German-language political and media text.
- **Good at:** Permissive licence and multilingual encoder for claim spotting.
- **Weak at:** Large for a classifier; narrow domain; little documentation.
- **Research note (no link, unverified):** No practitioner thread read.
- **Links:** [Hugging Face](https://huggingface.co/Sami92/XLM-R-Large-ClaimDetection)
- **Popularity:** 2 Hugging Face likes · 92 recent downloads · licence on record: cc-by-4.0

## Where to watch

- github.com/Yixiao-Song/VeriScore
- github.com/shmsw25/FActScore
- CLEF CheckThat! lab shared tasks (claim detection and normalisation)
- arxiv searches for atomic claim decomposition and decontextualisation
- huggingface.co/principled-intelligence (empty-card claim-extraction model seen)
