# Keyword and keyphrase extraction

*Family: [Documents & text](README.md) · 20 entries · maturity: mature · researched 2026-12-02*

Pulls the handful of words or short phrases that best summarise a document, either by statistics and graphs over the text or by small neural encoders and seq2seq models.

**Uses:** tagging notes and articles; search facets and index terms; feeding labels to topic models and tab or document grouping; subject indexing in libraries and archives; picking candidate terms before an LLM writes a title or summary

## State of play

The field is split between cheap unsupervised methods (TF-IDF, RAKE, YAKE, TextRank family, the pke collection) and embedding-based reranking such as KeyBERT, which needs only a small sentence-transformer. Supervised token-classification taggers (KBIR, DistilBERT trained on Inspec/KPTimes) and seq2seq generators (KeyBART, T5-small) still sit on the Hub from 2022 and are still the most downloaded dedicated keyphrase models. Almost nothing new and dedicated has appeared since; the fresh action is general zero-shot extractors (GLiNER2 and GLiNER2.5) and small instruct LLMs prompted for tags, plus a first long-context multilingual tagger (Northlight, 2026-11). Practitioners mostly treat these as cheap preprocessing: the usual advice is to widen the n-gram range, keep documents short or chunked, and expect noisy output on long multi-topic text. Open problems are long documents, absent (not literally present) keyphrases, non-English text and evaluation that matches what a human editor would pick.

## What's still missing

No maintained, permissively licensed, long-context keyphrase generator that also produces absent keyphrases; most dedicated models are 2022 Inspec-era checkpoints. Reddit threads could not be read in this run.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Annif](#annif) | tool-app | 2 GB | ≤16 GB | cpu | see repo (GitHub reports no single SPDX id) | active |
| [GLiNER2 and GLiNER2.5](#gliner2-and-gliner25) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | active |
| [KeyBERT](#keybert) | library | 0.3 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT | active |
| [KeyphraseVectorizers and PatternRank](#keyphrasevectorizers-and-patternrank) | library | 0.3 GB | ≤16 GB | cpu, nvidia, apple | BSD-3-Clause | maintained |
| [Northlight keyphrase-extraction-multilingual-small](#northlight-keyphrase-extraction-multilingual-small) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | active |
| [PyTextRank](#pytextrank) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [TF-IDF and c-TF-IDF (scikit-learn, BERTopic)](#tf-idf-and-c-tf-idf-scikit-learn-bertopic) | classical-method | 50 MB | ≤16 GB | cpu, browser, phone | BSD-3-Clause (scikit-learn), MIT (BERTopic) | active |
| [YAKE (Yet Another Keyword Extractor)](#yake-yet-another-keyword-extractor) | classical-method | 50 MB | ≤16 GB | cpu, phone, browser | see repo (GitHub reports no single SPDX id) | maintained |
| [Chinese keyphrase tools (jionlp extractor, pke_zh)](#chinese-keyphrase-tools-jionlp-extractor-pke_zh) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 (pke_zh); jionlp extractor repo declares none | stale |
| [EmbedRank (Swisscom)](#embedrank-swisscom) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [KeyBART](#keybart) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [KeyPhraseTransformer](#keyphrasetransformer) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | stale |
| [ml6team keyphrase-extraction-distilbert-inspec](#ml6team-keyphrase-extraction-distilbert-inspec) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | stale |
| [ml6team keyphrase-extraction-kbir-inspec](#ml6team-keyphrase-extraction-kbir-inspec) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT | stale |
| [ml6team keyphrase-generation-t5-small-inspec](#ml6team-keyphrase-generation-t5-small-inspec) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple, browser | MIT | stale |
| [pke (Python Keyphrase Extraction)](#pke-python-keyphrase-extraction) | library | 0.2 GB | ≤16 GB | cpu | GPL-3.0 | stale |
| [rake-nltk (RAKE)](#rake-nltk-rake) | library | 50 MB | ≤16 GB | cpu | MIT | stale |
| [span-marker keyphrase (tomaarsen)](#span-marker-keyphrase-tomaarsen) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [summa TextRank](#summa-textrank) | library | 50 MB | ≤16 GB | cpu | MIT | stale |
| [yanekyuk bert-uncased-keyword-extractor](#yanekyuk-bert-uncased-keyword-extractor) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | Apache-2.0 | stale |

## Entries

### Annif

**tool-app** · by National Library of Finland · n/a (ensemble of lexical and neural backends) params · needs about 2 GB of memory (estimate) · runs on cpu · licence: see repo (GitHub reports no single SPDX id) · released 2017-08 · active

- **What it does:** Automated subject indexing toolkit that maps documents onto a controlled vocabulary using several backends (lexical matching, YAKE-style and neural models) combined in ensembles.
- **Good at:** Production-grade tagging against a fixed thesaurus or ontology rather than free-form keywords.
- **Weak at:** Heavier setup (vocabularies, training projects); aimed at libraries and archives.
- **What people say:** One commenter lists Annif alongside Skosmos, the national library's vocabulary tool, as a tool in use. A pull request proposes an embedding-based matching backend for it.
- **Links:** [Repo](https://github.com/NatLibFi/Annif)
- **Discussion:** [1](https://news.ycombinator.com/item?id=22194118) · [2](https://github.com/NatLibFi/Annif/pull/914)
- **Popularity:** 280 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Annif is an automated subject indexing toolkit.” [source](https://github.com/NatLibFi/Annif)
- **Discussions that name it:** [1](https://github.com/NatLibFi/Annif/pull/926)

### GLiNER2 and GLiNER2.5

**neural-model** · by Fastino (GLiNER by Urchade Zaratiana et al.) · 190M to 210M (base), larger and multilingual variants exist params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** One small encoder that does zero-shot entity tagging, text classification, structured record extraction and relation extraction from a label schema you provide at run time, so 'keyphrase' or 'topic' can just be a label.
- **Good at:** Schema-driven extraction on CPU without fine-tuning; one model serves keywords, entities and classification together.
- **Weak at:** Not trained specifically for keyphrase ranking, so it tags rather than scoring importance; label wording matters.
- **What people say:** Users are interested in applying GLiNER2 to tasks beyond plain entity tagging, such as aspect-level sentiment extraction from product reviews, and want multilingual support for languages like Danish and other Scandinavian ones. Reported pain points include GPU use that doesn't seem to work, with one user seeing about a second of latency versus tens of milliseconds for the original GLiNER, and questions about how long an input the model can really handle. Contributors are also working on multi-GPU training and on making it easier to import into a vLLM serving path.
- **Links:** [Hugging Face](https://huggingface.co/fastino/gliner2-base-v1) · [Repo](https://github.com/fastino-ai/GLiNER2) · [Paper](https://arxiv.org/abs/2507.18546)
- **Family** (as declared on Hugging Face): others here built on it: [GLiNER2-Guardrails-PII-Multi](../documents-text/pii-detection-and-scrubbing.md#gliner2-guardrails-pii-multi), [GLiGuard-300M](../documents-text/toxicity-and-profanity-detection.md#gliguard-300m)
- **Discussion:** [1](https://github.com/fastino-ai/GLiNER2/issues/11) · [2](https://github.com/fastino-ai/GLiNER2/issues/6) · [3](https://github.com/fastino-ai/GLiNER2/issues/17) · [4](https://github.com/fastino-ai/GLiNER2/issues/42) · [5](https://github.com/fastino-ai/GLiNER2/pull/55) · [6](https://github.com/fastino-ai/GLiNER2/pull/144)
- **Popularity:** 2,516 GitHub stars · 107 Hugging Face likes · 168,006 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “GLiNER2 unifies Named Entity Recognition, Text Classification, Structured Data Extraction, and Relation Extraction into a single 205M parameter model.” [source](https://huggingface.co/fastino/gliner2-base-v1)

### KeyBERT

**library** · by Maarten Grootendorst (community) · n/a (uses a sentence-transformer, e.g. MiniLM, about 22M) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT · released 2020-10 · active

- **What it does:** Embeds the document and candidate n-grams with a sentence-transformer and ranks candidates by cosine similarity, with MMR and Max-Sum options for diversity. Also ships KeyLLM, which asks an LLM (local or hosted) to tag or refine keywords.
- **Good at:** Quick, model-agnostic keywords for short and medium texts; easy to swap in any embedding model; pairs naturally with BERTopic.
- **Weak at:** Long multi-topic documents; no notion of grammar so it can return odd phrases unless candidates are POS-filtered; single embedding per document.
- **What people say:** A GitHub issue from a user who preferred RAKE output on long business documents drew the reply that long texts mix topics and that widening the n-gram range and splitting documents helps. It remains the default recommendation in HN and forum threads for 'embedding-based keywords in a few lines'.
- **Links:** [Repo](https://github.com/MaartenGr/KeyBERT) · [Home](https://maartengr.github.io/KeyBERT/api/keybert.html)
- **Discussion:** [1](https://github.com/MaartenGr/KeyBERT/issues/25) · [2](https://news.ycombinator.com/item?id=24976986)
- **Popularity:** 4,225 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/MaartenGr/KeyBERT/issues/108) · [2](https://github.com/MaartenGr/KeyBERT/issues/187) · [3](https://news.ycombinator.com/item?id=35281972)

### KeyphraseVectorizers and PatternRank

**library** · by Tim Schopf (community) · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: BSD-3-Clause · released 2022-01 · maintained

- **What it does:** Builds candidate phrases with part-of-speech patterns (adjectives plus nouns) instead of fixed n-grams, then ranks them with a pretrained embedding model; plugs into KeyBERT and BERTopic.
- **Good at:** Gives grammatical, human-looking phrases from KeyBERT-style ranking.
- **Weak at:** Needs spaCy POS models per language; last pushed 2024-11; no long-document handling.
- **What people say:** Users report it works as expected inside BERTopic, but hit friction: a spaCy version incompatibility error, out-of-memory failures on a dataset of a few thousand documents in Colab and Kaggle, a pip install failure, no tagger for French, and a custom stopword list that seemed to have no effect with KeyBERT.
- **Links:** [Repo](https://github.com/TimSchopf/KeyphraseVectorizers) · [Paper](https://arxiv.org/pdf/2210.05245)
- **Discussion:** [1](https://github.com/TimSchopf/KeyphraseVectorizers/issues/6) · [2](https://github.com/TimSchopf/KeyphraseVectorizers/issues/3) · [3](https://github.com/TimSchopf/KeyphraseVectorizers/issues/28) · [4](https://github.com/TimSchopf/KeyphraseVectorizers/issues/2) · [5](https://github.com/TimSchopf/KeyphraseVectorizers/issues/1)
- **Popularity:** 270 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/TimSchopf/KeyphraseVectorizers/issues/7)

### Northlight keyphrase-extraction-multilingual-small

**neural-model** · by Northlight · 141M (mmBERT-small) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2026-11 · active

- **What it does:** Multilingual extractive keyphrase tagger with an 8,192-token window, trained only on author-supplied keyphrases from CC-BY and CC0 scholarly corpora; ships int8 ONNX for in-browser use.
- **Good at:** Long documents and many languages in one small model with clean, permissive training data.
- **Weak at:** Brand new with almost no usage yet; scholarly-text bias; about 270 MB quantised download for the browser build.
- **Research note (no link, unverified):** Very new (2026-11), so no practitioner reports yet; the card itself pitches it as a drop-in replacement for the older English BERT tagger.
- **Links:** [Hugging Face](https://huggingface.co/northlight-ai/keyphrase-extraction-multilingual-small)
- **Family** (as declared on Hugging Face): quantized from [jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- **Popularity:** 32 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “An MIT-licensed, 141M-parameter, 8,192-token multilingual extractive keyphrase tagger fine-tuned from jhu-clsp/mmBERT-small exclusively on publisher/author-supplied verbatim keyphrases from commercial-use CC-BY and CC0 scholarly corpora (HAL Open Archive and DOAJ).” [source](https://huggingface.co/northlight-ai/keyphrase-extraction-multilingual-small)

### PyTextRank

**library** · by DerwenAI · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016-10 · maintained

- **What it does:** spaCy pipeline component implementing TextRank and its variants (PositionRank, Biased TextRank) to rank phrases and sentences by graph centrality.
- **Good at:** Fits straight into a spaCy pipeline; gives ranked phrases and extractive summary sentences from one pass.
- **Weak at:** Quality tied to the spaCy model; graph methods favour frequent generic phrases; English-centric in practice.
- **What people say:** Hacker News at launch asked how it differed from the summanlp TextRank package; the spaCy integration is the usual answer. Still receiving pushes in 2026.
- **Links:** [Repo](https://github.com/DerwenAI/pytextrank)
- **Discussion:** [1](https://news.ycombinator.com/item?id=12633340)
- **Popularity:** 2,216 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=12634010) · [2](https://github.com/DerwenAI/pytextrank/issues/47) · [3](https://github.com/DerwenAI/pytextrank/issues/42)

### TF-IDF and c-TF-IDF (scikit-learn, BERTopic)

**classical-method** · by community · needs about 50 MB of memory (estimate) · runs on cpu, browser, phone · licence: BSD-3-Clause (scikit-learn), MIT (BERTopic) · released 2010 · active

- **What it does:** Scores terms by how distinctive they are against a corpus; class-based c-TF-IDF (used in BERTopic) scores terms that distinguish one group of documents from the rest.
- **Good at:** Strong, explainable baseline when you have a corpus; c-TF-IDF is what Firefox's tab-group labeller uses to pick distinct keywords for a group.
- **Weak at:** Needs a reference corpus to be meaningful; single-document use degenerates to frequency counting; no phrase understanding.
- **What people say:** Firefox's smart-tab-grouping write-up states it picks distinct keywords with c-TF-IDF before handing them to a tiny generator, which is a good public example of the classical-plus-neural split.
- **Links:** [Repo](https://github.com/MaartenGr/BERTopic) · [Home](https://github.com/scikit-learn/scikit-learn)
- **Discussion:** [1](https://github.com/mozilla/smart-tab-grouping)
- **Popularity:** 7,996 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/MaartenGr/BERTopic/issues/90) · [2](https://github.com/MaartenGr/BERTopic/issues/151)

### YAKE (Yet Another Keyword Extractor)

**classical-method** · by INESC TEC / LIAAD · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: see repo (GitHub reports no single SPDX id) · released 2018-11 · maintained

- **What it does:** Unsupervised single-document keyword scoring from statistical features (casing, position, frequency, context spread, sentence spread); no model download and many languages via stopword lists.
- **Good at:** Speed, zero dependencies on models, works offline on a phone or in a script, multilingual by swapping stopwords.
- **Weak at:** No semantic understanding; a position feature favours terms near the top of the document; weak on long documents and on languages without whitespace segmentation.
- **What people say:** Issue threads show recurring asks for custom stopwords, Chinese support and long-document handling, and one reply in the long-document issue notes that the position feature assumes important words appear early. The public demo and API were reported down in 2022. Ports to Swift and TypeScript exist because people embed it in apps.
- **Links:** [Repo](https://github.com/INESCTEC/yake)
- **Discussion:** [1](https://github.com/INESCTEC/yake/issues/46) · [2](https://github.com/INESCTEC/yake/issues/40) · [3](https://github.com/INESCTEC/yake/issues/75)
- **Popularity:** 1,895 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “YAKE! is a lightweight unsupervised automatic keyword extraction method that uses text statistical features to select the most important keywords from a document.” [source](https://github.com/INESCTEC/yake)

### Chinese keyphrase tools (jionlp extractor, pke_zh)

**library** · by community · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 (pke_zh); jionlp extractor repo declares none · released 2019-04 · stale

- **What it does:** Chinese-specific keyphrase extractors; the jionlp one advertises about 35 MB of memory, pke_zh ports KeyBERT, PositionRank, TopicRank and TextRank to Chinese.
- **Good at:** Chinese text where whitespace-based tools such as YAKE fail.
- **Weak at:** Last pushes 2023-11 and 2024-03; sparse documentation in English.
- **What people say:** Appear because a YAKE issue asked about Chinese and found no support; no other thread read.
- **Links:** [Repo](https://github.com/dongrixinyu/chinese_keyphrase_extractor)
- **Discussion:** [1](https://github.com/INESCTEC/yake/issues/40)
- **Popularity:** 553 GitHub stars
- **Discussions that name it:** [1](https://github.com/dongrixinyu/chinese_keyphrase_extractor/issues/6) · [2](https://github.com/dongrixinyu/chinese_keyphrase_extractor/issues/1) · [3](https://github.com/dongrixinyu/chinese_keyphrase_extractor/issues/10)

### EmbedRank (Swisscom)

**library** · by Swisscom AI research · n/a (uses sentence embeddings) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017-08 · stale

- **What it does:** Original unsupervised method that ranks candidate phrases by embedding similarity to the document, the idea KeyBERT later popularised.
- **Good at:** Historical reference implementation of embedding-based keyphrase ranking.
- **Weak at:** Old embedding stack (Sent2Vec), last pushed 2023-04, superseded by KeyBERT-style tooling.
- **Research note (no link, unverified):** No recent practitioner thread read; listed because it is the ancestor method people cite.
- **Links:** [Repo](https://github.com/swisscom/ai-research-keyphrase-extraction)
- **Popularity:** 442 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/swisscom/ai-research-keyphrase-extraction/issues/20) · [2](https://github.com/swisscom/ai-research-keyphrase-extraction/issues/21) · [3](https://github.com/swisscom/ai-research-keyphrase-extraction/issues/29) · [4](https://github.com/swisscom/ai-research-keyphrase-extraction/issues/19) · [5](https://github.com/swisscom/ai-research-keyphrase-extraction/issues/13)

### KeyBART

**neural-model** · by Bloomberg · about 140M (BART-base) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022-03 · stale

- **What it does:** BART pretrained to emit keyphrases in a concatenated sequence format, so it can generate keyphrases that never appear verbatim in the text.
- **Good at:** Keyphrase generation (present and absent phrases) from a short document; seq2seq so you can fine-tune on your own tags.
- **Weak at:** Needs fine-tuning for best use; slower than tagging; output order and count are not controlled.
- **Research note (no link, unverified):** Cited as the starting point for generative keyphrase work; community fine-tunes (ml6team KeyBART-Inspec, T5-small variants) exist, but no recent practitioner thread read.
- **Links:** [Hugging Face](https://huggingface.co/bloomberg/KeyBART) · [Paper](https://aclanthology.org/2022.findings-naacl.67.pdf)
- **Popularity:** 40 Hugging Face likes · 846 recent downloads · licence on record: apache-2.0

### KeyPhraseTransformer

**neural-model** · by snrspeaks (community) · T5-based params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2022-03 · stale

- **What it does:** Pip-installable T5 keyphrase generator wrapper.
- **Good at:** Simple API.
- **Weak at:** Unmaintained since 2022.
- **Research note (no link, unverified):** Low usage; listed as an older alternative to KeyBERT.
- **Links:** [Hugging Face](https://huggingface.co/snrspeaks/KeyPhraseTransformer)
- **Popularity:** 9 Hugging Face likes · 468 recent downloads · licence on record: mit

### ml6team keyphrase-extraction-distilbert-inspec

**neural-model** · by ML6 · about 66M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2022-03 · stale

- **What it does:** Smaller DistilBERT version of the same token-classification keyphrase tagger, with KPTimes and OpenKP variants for news and web text.
- **Good at:** CPU-friendly tagging when KBIR is too heavy; news and web variants exist.
- **Weak at:** Lower quality than KBIR; same short-text and 512-token limits.
- **Research note (no link, unverified):** Little discussion; used as the lightweight fallback in the same family.
- **Links:** [Hugging Face](https://huggingface.co/ml6team/keyphrase-extraction-distilbert-inspec)
- **Popularity:** 31 Hugging Face likes · 1,802 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “This model uses distilbert as its base model and fine-tunes it on the Inspec dataset.” [source](https://huggingface.co/ml6team/keyphrase-extraction-distilbert-inspec)

### ml6team keyphrase-extraction-kbir-inspec

**neural-model** · by ML6 · about 125M (RoBERTa-base size) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT · released 2022-03 · stale

- **What it does:** Token-classification tagger (KBIR pretraining, Inspec fine-tune) that marks keyphrase spans in the text; sibling checkpoints exist for KPTimes, OpenKP, SemEval-2017 and KPCrowd.
- **Good at:** Best-known supervised extractive tagger on the Hub for English scientific abstracts; one forward pass.
- **Weak at:** Trained on short abstract-style text so it drifts on long or informal text; extractive only; 512-token window.
- **What people say:** By far the most downloaded dedicated keyphrase model on the Hub. An HN commenter in 2023 called it a decent tool for scanning the stream of new publications while leaving the last mile to a human.
- **Links:** [Hugging Face](https://huggingface.co/ml6team/keyphrase-extraction-kbir-inspec) · [Paper](https://arxiv.org/abs/2112.08547)
- **Discussion:** [1](https://news.ycombinator.com/item?id=34774952)
- **Popularity:** 134 Hugging Face likes · 83,699 recent downloads · licence on record: mit

### ml6team keyphrase-generation-t5-small-inspec

**neural-model** · by ML6 · about 60M (T5-small) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: MIT · released 2022-04 · stale

- **What it does:** T5-small fine-tuned to generate keyphrases from abstracts; OpenKP and KeyBART variants sit beside it.
- **Good at:** Tiny seq2seq keyphrase generator that runs on CPU.
- **Weak at:** Abstract-domain training, short context, little maintenance.
- **Research note (no link, unverified):** No recent practitioner thread read.
- **Links:** [Hugging Face](https://huggingface.co/ml6team/keyphrase-generation-t5-small-inspec)
- **Family** (as declared on Hugging Face): fine-tuned from [google-t5/t5-small](https://huggingface.co/google-t5/t5-small)
- **Popularity:** 6 Hugging Face likes · 296 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “This model uses T5-small model as its base model and fine-tunes it on the Inspec dataset.” [source](https://huggingface.co/ml6team/keyphrase-generation-t5-small-inspec)

### pke (Python Keyphrase Extraction)

**library** · by Florian Boudin (LS2N) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2015-11 · stale

- **What it does:** Toolkit bundling many classic extractors in one API: TF-IDF, KP-Miner, YAKE, TextRank, SingleRank, TopicRank, PositionRank, MultipartiteRank, plus supervised Kea and WINGNUS.
- **Good at:** Reproducing academic baselines and comparing graph-based and statistical methods on the same pipeline.
- **Weak at:** Last push 2023-07; depends on spaCy models and old APIs; GPL-3.0 limits embedding in closed products; no neural reranking.
- **What people say:** The tracker has open requests to add RAKE and other newer algorithms, which tells you it is treated as a reference collection rather than something actively extended.
- **Links:** [Repo](https://github.com/boudinfl/pke)
- **Discussion:** [1](https://github.com/boudinfl/pke/issues/138) · [2](https://github.com/boudinfl/pke/issues/180)
- **Popularity:** 1,591 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/boudinfl/pke/issues/67) · [2](https://github.com/boudinfl/pke/issues/147) · [3](https://github.com/boudinfl/pke/issues/44) · [4](https://github.com/boudinfl/pke/issues/188) · [5](https://github.com/boudinfl/pke/issues/172)

### rake-nltk (RAKE)

**library** · by community (csurfer) · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2017-01 · stale

- **What it does:** Rapid Automatic Keyword Extraction: splits text at stopwords and punctuation into candidate phrases and scores them by word co-occurrence degree over frequency.
- **Good at:** Tiny, fast, dependency-light multi-word phrase candidates; a common first baseline.
- **Weak at:** Long, noisy candidate phrases; depends on NLTK stopword data; no semantics; last release 2022-12.
- **What people say:** Was posted to Hacker News in 2017 as a Python RAKE implementation. In the KeyBERT issue above a user said RAKE gave them better-looking phrases than KeyBERT on long documents, which is why it still turns up as a baseline.
- **Links:** [Repo](https://github.com/csurfer/rake-nltk)
- **Discussion:** [1](https://github.com/MaartenGr/KeyBERT/issues/25)
- **Popularity:** 1,085 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “RAKE short for Rapid Automatic Keyword Extraction algorithm, is a domain independent keyword extraction algorithm which tries to determine key phrases in a body of text by analyzing the frequency of word appearance and its co-occurance with other words in the text.” [source](https://github.com/csurfer/rake-nltk)
- **Discussions that name it:** [1](https://github.com/csurfer/rake-nltk/issues/35) · [2](https://github.com/csurfer/rake-nltk/pull/33) · [3](https://github.com/csurfer/rake-nltk/issues/4)

### span-marker keyphrase (tomaarsen)

**neural-model** · by Tom Aarsen · about 110M (BERT-base) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-09 · stale

- **What it does:** SpanMarker NER-style model trained on Inspec to tag keyphrase spans, usable through the SpanMarker library.
- **Good at:** Example of span-level keyphrase tagging that handles nested and overlapping spans.
- **Weak at:** Demo-scale checkpoint; very few downloads; abstract domain only.
- **Research note (no link, unverified):** No practitioner thread read.
- **Links:** [Hugging Face](https://huggingface.co/tomaarsen/span-marker-bert-base-uncased-keyphrase-inspec)
- **Popularity:** 12 Hugging Face likes · 49 recent downloads · licence on record: apache-2.0

### summa TextRank

**library** · by community (summanlp) · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2014-09 · stale

- **What it does:** Pure-Python TextRank for keywords and extractive summaries with no model dependencies.
- **Good at:** Install-and-go keyword and summary baseline with built-in stopwords for several languages.
- **Weak at:** Not updated since 2023-03; older unigram-style keywords; no semantics.
- **What people say:** Appears as the 'other TextRank implementation' in the HN thread on PyTextRank; used mostly as a lightweight baseline.
- **Links:** [Repo](https://github.com/summanlp/textrank)
- **Discussion:** [1](https://news.ycombinator.com/item?id=12633340)
- **Popularity:** 1,269 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/summanlp/textrank/issues/5) · [2](https://github.com/summanlp/textrank/issues/46) · [3](https://github.com/summanlp/textrank/pull/56) · [4](https://github.com/summanlp/textrank/issues/54) · [5](https://github.com/summanlp/textrank/issues/3)

### yanekyuk bert-uncased-keyword-extractor

**neural-model** · by community (yanekyuk) · about 110M (BERT-base uncased) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Apache-2.0 · released 2022-06 · stale

- **What it does:** BIO token tagger (O, B-KEY, I-KEY) for English keyword spans; its label scheme became the de facto drop-in format for other keyword taggers.
- **Good at:** Simple English keyword tagging through the standard token-classification pipeline.
- **Weak at:** English only, uncased, short context; no documented training data.
- **Research note (no link, unverified):** Sizeable download count for its niche; the Northlight model below explicitly documents a one-line drop-in swap for it.
- **Links:** [Hugging Face](https://huggingface.co/yanekyuk/bert-uncased-keyword-extractor)
- **Popularity:** 46 Hugging Face likes · 10,603 recent downloads · licence on record: apache-2.0

## Where to watch

- huggingface.co/ml6team and bloomberg keyphrase models
- github.com/MaartenGr (KeyBERT, BERTopic)
- github.com/fastino-ai (GLiNER2)
- github.com/boudinfl/pke issues for new algorithms
- ACL Anthology keyphrase workshop papers
- r/LanguageTechnology and r/MachineLearning (not directly readable by this run)
