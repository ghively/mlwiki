# Sentence boundary detection and text segmentation

*Family: [Documents & text](README.md) · 9 entries · maturity: mature · researched 2026-12-02*

Splits raw text into sentences, paragraphs or other meaningful units, handling abbreviations, missing punctuation and noisy input.

**Uses:** Preprocessing before translation, NER or summarisation; Cleaning ASR and OCR output that lacks punctuation; Splitting documents into chunks for retrieval pipelines; Subtitle and caption line breaking

## State of play

Rule and regex splitters (NLTK Punkt, pySBD, syntok, BlingFire, the spaCy sentencizer) remain the default because they are tiny and fast, but they struggle with unpunctuated or messy text. The neural option people now reach for is SaT/wtpsplit, a small multilingual token-classifier (1 to 12 transformer layers, 85 languages, MIT) with ONNX, LoRA and length-constrained splitting. Community ONNX, CoreML, OpenVINO and int8 conversions of sat-3l-sm exist on the Hub. Several once-common splitters are now archived or unmaintained (the mediacloud sentence-splitter was archived in September 2025; pySBD has an open issue asking to archive it). Semantic chunkers for RAG (Chonkie and similar) build on sentence splitting and add embedding-based boundaries, which blurs into a separate chunking category.

## What's still missing

No small open model handles sentence splitting inside code, tables or heavily markup-mixed text well; benchmarks for non-prose domains (legal, chat logs) are thin.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BlingFire](#blingfire) | library | 0.1 GB | ≤16 GB | cpu, browser | MIT | maintained |
| [Chonkie](#chonkie) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [NLTK Punkt sentence tokenizer](#nltk-punkt-sentence-tokenizer) | classical-method | 0.1 GB | ≤16 GB | cpu | Apache-2.0 (code); corpora have their own terms | maintained |
| [SaT (Segment any Text) / wtpsplit](#sat-segment-any-text--wtpsplit) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [spaCy sentencizer and parser-based boundaries](#spacy-sentencizer-and-parser-based-boundaries) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [pySBD](#pysbd) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |
| [sentence-splitter (mediacloud)](#sentence-splitter-mediacloud) | library | 0.1 GB | ≤16 GB | cpu | LGPL-3.0-or-later | stale |
| [syntok](#syntok) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |
| [WtP (Where's the Point)](#wtp-wheres-the-point) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | superseded |

## Entries

### BlingFire

**library** · by Microsoft · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2019 · maintained

- **What it does:** Finite-state-machine and regex text toolkit used inside Bing, offering a default pattern-based sentence breaker plus fast tokenizers (WordPiece, BPE, Unigram) with Python, C#, Rust, JS (WASM) and Ruby bindings.
- **Good at:** Raw throughput on large corpora; no model download for sentence breaking; embedding into non-Python stacks.
- **Weak at:** Rule-based so punctuation-free text is not handled; authors' speed claims are self-reported.
- **What people say:** Users praise how easy it is to install with pip install blingfire, and its name is often confused with Bing Fire. One user trying to add GPT-2 to its tokenizer got only an unknown token back.
- **Links:** [Repo](https://github.com/microsoft/BlingFire)
- **Discussion:** [1](https://news.ycombinator.com/item?id=19688145) · [2](https://news.ycombinator.com/item?id=19688197) · [3](https://github.com/microsoft/BlingFire/issues/82)
- **Popularity:** 1,894 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/microsoft/BlingFire/issues/9) · [2](https://github.com/microsoft/BlingFire/issues/171) · [3](https://github.com/microsoft/BlingFire/issues/142)

### Chonkie

**library** · by Chonkie Inc · n/a (uses external embedding models) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024 · active

- **What it does:** Lightweight chunking library for RAG with token, sentence, semantic, late and neural chunkers, plus a pipeline API and self-hosted REST server.
- **Good at:** Fast, small install (about 49 MB) and many chunking strategies behind one API; works with local sentence-transformers models.
- **Weak at:** Speed and size figures are self-reported; the quality of semantic chunking depends on the embedding model you plug in.
- **What people say:** Its maintainers use Chonkie to chunk large volumes of text for deep research agents that keep reports updated, and they found it slow at that scale. That led to a faster chunker, FastChunker, installable with pip install chonkie\[fast\].
- **Links:** [Repo](https://github.com/chonkie-inc/chonkie)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46501666) · [2](https://news.ycombinator.com/item?id=46502188)
- **Popularity:** 4,858 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/feyninc/chonkie/pull/504)

### NLTK Punkt sentence tokenizer

**classical-method** · by NLTK project · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (code); corpora have their own terms · released 2006 · maintained

- **What it does:** Unsupervised statistical sentence splitter that learns abbreviations, collocations and sentence starters from raw text; pretrained models ship for roughly twenty languages and you can train your own.
- **Good at:** A quick baseline; trainable on your own domain without labels; tiny.
- **Weak at:** Dependent on abbreviation statistics, so it struggles on domains unlike its training text and on text without punctuation.
- **What people say:** A user reported that nltk.download('punkt') crashed their jobs because NLTK fetches the models from GitHub. A security issue reports a remote-code-execution risk in NLTK's data package download path, which can affect pickled packages.
- **Links:** [Repo](https://github.com/nltk/nltk)
- **Discussion:** [1](https://news.ycombinator.com/item?id=29363649) · [2](https://github.com/nltk/nltk/issues/3266)
- **Popularity:** 14,776 GitHub stars · licence on record: Apache-2.0

### SaT (Segment any Text) / wtpsplit

**neural-model** · by Segment-any-Text (Frohmann, Minixhofer et al.) · 3L model about 0.2B as stored (F32); 1L to 12L variants params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024 · active

- **What it does:** Token-classification model that predicts sentence boundaries without needing punctuation, in 85 languages, with an -sm variant for general sentence splitting and LoRA adapters for style or domain adaptation. The wtpsplit library adds length-constrained splitting, paragraph segmentation and ONNX or torch.compile acceleration.
- **Good at:** Text with missing, wrong or unusual punctuation; many languages with one model; adapting to a domain with few examples; running on CPU through ONNX.
- **Weak at:** Heavier than a regex splitter; no parameter table in the README so sizing needs a download; very short latency budgets favour rule-based splitters.
- **What people say:** The model card shows very heavy use (hundreds of thousands of monthly downloads for sat-3l-sm), and third parties have published CoreML, OpenVINO, int8 ONNX and Triton conversions. The wtpsplit issue tracker is nearly empty, which suggests either stability or low reporting.
- **Links:** [Hugging Face](https://huggingface.co/segment-any-text/sat-3l-sm) · [Repo](https://github.com/segment-any-text/wtpsplit) · [Paper](https://arxiv.org/abs/2406.16678)
- **Discussion:** [1](https://github.com/segment-any-text/wtpsplit/issues)
- **Popularity:** 1,386 GitHub stars · 14 Hugging Face likes · 514,552 recent downloads · licence on record: mit
- **Discussions that name it:** [1](https://github.com/segment-any-text/wtpsplit/issues/11) · [2](https://github.com/segment-any-text/wtpsplit/issues/26) · [3](https://github.com/segment-any-text/wtpsplit/issues/130) · [4](https://github.com/segment-any-text/wtpsplit/issues/5)

### spaCy sentencizer and parser-based boundaries

**library** · by Explosion · rule-based sentencizer: n/a; parser models 12M to 400M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2015 · active

- **What it does:** A punctuation rule component (sentencizer) and dependency-parse-derived sentence boundaries inside spaCy pipelines, plus a statistical senter component.
- **Good at:** Already in the pipeline if you use spaCy; parser boundaries handle some unpunctuated text.
- **Weak at:** Parser-based splitting is slow compared with dedicated splitters and inherits parser errors.
- **Research note (no link, unverified):** Common default in spaCy-based stacks; people swap in pySBD or SaT when spaCy splits wrongly.
- **Links:** [Home](https://spacy.io)

### pySBD

**library** · by Nipun Sadvilkar · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · stale

- **What it does:** Python port of the Ruby Pragmatic Segmenter: a rule-based splitter with 22 language rule sets and a spaCy component, designed to work out of the box with no model download.
- **Good at:** Messy English with abbreviations, lists and quotes; zero-dependency use; spaCy integration.
- **Weak at:** Quote and punctuation edge cases in German, Arabic comma splitting, a regex backtracking problem in the HTML tag rule, and broken spaCy examples on newer spaCy.
- **What people say:** The issue tracker (27 open) is dominated by wrong-split reports in German and quotation handling, spaCy version breakage and requests for more languages; one issue asks to archive the repo, which signals little maintenance.
- **Links:** [Repo](https://github.com/nipunsadvilkar/pySBD)
- **Discussion:** [1](https://github.com/nipunsadvilkar/pySBD/issues)
- **Popularity:** 943 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This project is a direct port of ruby gem - Pragmatic Segmenter which provides rule-based sentence boundary detection.” [source](https://github.com/nipunsadvilkar/pySBD)
- **Discussions that name it:** [1](https://github.com/nipunsadvilkar/pySBD/pull/70) · [2](https://github.com/nipunsadvilkar/pySBD/issues/39) · [3](https://github.com/nipunsadvilkar/pySBD/issues/76)

### sentence-splitter (mediacloud)

**library** · by Media Cloud · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0-or-later · released 2018 · stale

- **What it does:** Heuristic splitter ported from the Lingua::Sentence Perl module with 24 language prefix lists; extendable with a non-breaking-prefix file for other Latin-script languages.
- **Good at:** Simple multilingual splitting with user-supplied abbreviation lists.
- **Weak at:** Archived and read-only since September 2025; heuristic only.
- **Research note (no link, unverified):** Archived by its owner, so existing users must fork or migrate.
- **Links:** [Repo](https://github.com/mediacloud/sentence-splitter)
- **Popularity:** 257 GitHub stars
- **Discussions that name it:** [1](https://github.com/mediacloud/sentence-splitter/issues/2) · [2](https://github.com/mediacloud/sentence-splitter/issues/1) · [3](https://github.com/mediacloud/sentence-splitter/issues/5)

### syntok

**library** · by Florian Leitner · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017 · stale

- **What it does:** Tokenizer and sentence/paragraph segmenter (segtok v2) aimed at English, Spanish and German, with a streaming API.
- **Good at:** Clean, deterministic splitting of well-formed European-language prose; paragraph structure.
- **Weak at:** Other language families; no recent activity visible.
- **Research note (no link, unverified):** Used mainly as a lightweight alternative inside scientific text pipelines.
- **Links:** [Repo](https://github.com/fnl/syntok)
- **Popularity:** 212 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/fnl/syntok/pull/18) · [2](https://github.com/fnl/syntok/issues/28) · [3](https://github.com/fnl/syntok/issues/9) · [4](https://github.com/fnl/syntok/issues/15)

### WtP (Where's the Point)

**neural-model** · by Minixhofer et al. · small (bert-mini and up) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023 · superseded

- **What it does:** Earlier multilingual boundary-detection models from the same group, kept in wtpsplit for reproducibility. SaT is the recommended replacement.
- **Good at:** Reproducing older results; very small bert-mini sized variants.
- **Weak at:** The README itself steers people to SaT.
- **Research note (no link, unverified):** Mostly encountered as the predecessor in wtpsplit.
- **Links:** [Repo](https://github.com/segment-any-text/wtpsplit)
- **Popularity:** 1,386 GitHub stars · licence on record: MIT

## Where to watch

- github.com/segment-any-text/wtpsplit
- huggingface.co/segment-any-text
- github.com/nipunsadvilkar/pySBD
- r/LanguageTechnology
- r/Rag (chunking threads)
