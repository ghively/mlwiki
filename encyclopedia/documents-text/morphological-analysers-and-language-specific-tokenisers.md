# Morphological analysers and language-specific tokenisers

*Family: [Documents & text](README.md) · 20 entries · maturity: mature · researched 2026-12-02*

Segments words and analyses their morphology (lemma, part of speech, inflection) for languages where whitespace tokenisation fails or morphology is rich.

**Uses:** Japanese, Chinese, Thai and Korean tokenisation for search and NLP; Lemmatisation for Russian, Turkish, Finnish and Arabic; Pre-modern language processing; Index analysers for search engines

## State of play

Japanese is dominated by MeCab (via fugashi with UniDic) and Sudachi, with the Rust ports Sudachi.rs and Lindera providing fast alternatives. Korean uses Kiwi, Open Korean Text and the KoNLPy wrapper. Chinese segmentation still often means jieba. Russian has pymorphy3 (successor to the unmaintained pymorphy2); Thai has PyThaiNLP; Arabic has CAMeL Tools; Hebrew has DictaBERT joint and morph models; Turkish has Zemberek; Finnish has Voikko. Pre-trained UD pipelines (Stanza, UDPipe) cover 60+ languages. Neural joint models are replacing rule engines in Hebrew and Japanese, but dictionary-based analysers stay popular for speed and predictability.

## What's still missing

Many languages (Vietnamese, Indonesian, Hindi and Bantu languages) lack a single widely used open analyser; UD pipelines fill in but lemma quality is uneven.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CAMeL Tools](#camel-tools) | library | 2 GB | ≤16 GB | cpu | MIT | active |
| [CLTK (Classical Language Toolkit)](#cltk-classical-language-toolkit) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [DictaBERT joint, morph and lex models](#dictabert-joint-morph-and-lex-models) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 | active |
| [fugashi (MeCab wrapper)](#fugashi-mecab-wrapper) | library | 0.2 GB | ≤16 GB | cpu | MIT (bundled MeCab binaries BSD) | maintained |
| [GiNZA](#ginza) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Janome](#janome) | library | 0.3 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Kiwi (kiwipiepy)](#kiwi-kiwipiepy) | library | 0.3 GB | ≤16 GB | cpu, browser, phone | Apache-2.0 (LGPL up to 0.23.2) | active |
| [Lindera](#lindera) | library | 0.3 GB | ≤16 GB | cpu, browser | MIT | active |
| [pymorphy3](#pymorphy3) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [PyThaiNLP](#pythainlp) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 (code); CC0/CC-BY-4.0 (data and models) | active |
| [Stanza](#stanza) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Sudachi.rs](#sudachirs) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [UDPipe](#udpipe) | library | 0.5 GB | ≤16 GB | cpu | MPL-2.0 (software); CC-BY-NC-SA-4.0 (models) | maintained |
| [Voikko (libvoikko, voikko-fi)](#voikko-libvoikko-voikko-fi) | library | 0.1 GB | ≤16 GB | cpu | see repository (licence not shown on page) | maintained |
| [Zemberek-NLP](#zemberek-nlp) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [jieba](#jieba) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |
| [KoNLPy](#konlpy) | library | 1 GB | ≤16 GB | cpu | GPL | stale |
| [MeCab](#mecab) | classical-method | 0.2 GB | ≤16 GB | cpu | unknown from page (GPL/LGPL/BSD triple licence per project history) | stale |
| [Open Korean Text (Okt)](#open-korean-text-okt) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [SudachiPy](#sudachipy) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | superseded |

## Entries

### CAMeL Tools

**library** · by CAMeL Lab, NYU Abu Dhabi · n/a (dictionary plus small neural models) params · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · active

- **What it does:** Arabic NLP suite with morphological analysis, disambiguation, generation, reinflection, dialect ID, NER, POS and sentiment.
- **Good at:** Arabic morphology across dialects.
- **Weak at:** Needs Rust compiler and, on Linux, CMake and Boost; dialect ID not on Windows.
- **What people say:** Users report errors when loading the AraBERT sentiment model through SentimentAnalyzer.pretrained(), and say that fixes suggested in an earlier closed issue did not resolve it.
- **Links:** [Repo](https://github.com/CAMeL-Lab/camel_tools)
- **Discussion:** [1](https://github.com/CAMeL-Lab/camel_tools/issues/63)
- **Popularity:** 598 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “CAMeL Tools currently provides utilities for pre-processing, morphological modeling, Dialect Identification, Named Entity Recognition and Sentiment Analysis.” [source](https://github.com/CAMeL-Lab/camel_tools)
- **When to use it, from the project's page** (picked by a model, not rewritten): “CAMeL Tools currently provides utilities for pre-processing, morphological modeling, Dialect Identification, Named Entity Recognition and Sentiment Analysis.” [source](https://github.com/CAMeL-Lab/camel_tools)
- **Discussions that name it:** [1](https://github.com/CAMeL-Lab/camel_tools/issues/17) · [2](https://github.com/CAMeL-Lab/camel_tools/issues/16)

### CLTK (Classical Language Toolkit)

**library** · by Kyle P. Johnson and contributors · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014 · active

- **What it does:** Python NLP for pre-modern languages (Latin, Greek and almost 20 more) with pipelines for tokenisation, lemmatisation and tagging, plus optional Stanza or local Ollama back-ends.
- **Good at:** Historical languages; reproducible pipelines.
- **Weak at:** Pre-1.0 code lives on an old branch; model quality varies by language.
- **What people say:** A pull request proposes an Old English orthography-to-phonology module, and its author notes that it overlaps with existing phonology utilities in the library.
- **Links:** [Repo](https://github.com/cltk/cltk)
- **Discussion:** [1](https://github.com/cltk/cltk/pull/890)
- **Popularity:** 929 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The Classical Language Toolkit (CLTK) is a Python library offering natural language processing (NLP) for pre-modern languages.” [source](https://github.com/cltk/cltk)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The Classical Language Toolkit (CLTK) is a Python library offering natural language processing (NLP) for pre-modern languages.” [source](https://github.com/cltk/cltk)
- **Discussions that name it:** [1](https://github.com/cltk/cltk/issues/359) · [2](https://github.com/cltk/cltk/issues/313) · [3](https://github.com/cltk/cltk/issues/492) · [4](https://github.com/cltk/cltk/issues/619)

### DictaBERT joint, morph and lex models

**neural-model** · by DICTA · tiny to large (BERT-base about 0.1B) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 · released 2023 · active

- **What it does:** Hebrew BERT family with joint models for segmentation, POS, morphology, lemmas, NER and syntax, plus a tiny-joint variant.
- **Good at:** Open Hebrew morphology in one pass.
- **Weak at:** Hebrew only; custom inference code.
- **Research note (no link, unverified):** The joint model has tens of thousands of downloads; an ONNX NER conversion exists.
- **Links:** [Hugging Face](https://huggingface.co/dicta-il/dictabert-joint)
- **Popularity:** 5 Hugging Face likes · 21,872 recent downloads · licence on record: cc-by-4.0

### fugashi (MeCab wrapper)

**library** · by Paul McCann (polm) · n/a (UniDic 3.1.0 about 770 MB; unidic-lite smaller) params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT (bundled MeCab binaries BSD) · released 2019 · maintained

- **What it does:** Cython wrapper for MeCab with prebuilt wheels for Linux, macOS Intel and Windows, usable with UniDic or any dictionary.
- **Good at:** Fast Japanese tokenisation with easy pip installs; the standard behind Hugging Face Japanese tokenisers and cutlet.
- **Weak at:** No wheels for Alpine, 32-bit Windows or PowerPC; intermittent crashes reported with some options; Python 3.15 support request pending.
- **What people say:** The issue tracker shows crash reports with -Odump plus nbest, repeated parseToNode problems and requests for UniDic 3.1.1 support; issues may be written in Japanese or English.
- **Links:** [Repo](https://github.com/polm/fugashi)
- **Discussion:** [1](https://github.com/polm/fugashi/issues)
- **Popularity:** 538 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49312152) · [2](https://github.com/polm/fugashi/issues/49) · [3](https://github.com/polm/fugashi/pull/104)

### GiNZA

**library** · by Megagon Labs / NINJAL · ja_ginza small; ja_ginza_electra and ja_ginza_bert_large transformer params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · active

- **What it does:** spaCy Japanese pipeline on Sudachi tokenisation with Universal Dependencies parsing, POS, NER and bunsetsu extraction.
- **Good at:** Full Japanese NLP in spaCy including dependency parsing.
- **Weak at:** Transformer models want about 16 GB; recent releases require Python 3.10 and spaCy 3.8.
- **What people say:** A GitHub issue reports multiple roots in the dependency parse for a Japanese sentence containing a katakana name with a middle dot, in the output of ginza's C mode.
- **Links:** [Repo](https://github.com/megagonlabs/ginza)
- **Discussion:** [1](https://github.com/megagonlabs/ginza/issues/42)
- **Popularity:** 880 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/megagonlabs/ginza/pull/265)

### Janome

**library** · by Tomoko Uchida (mocobeta) · n/a (IPADIC) params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015 · maintained

- **What it does:** Pure-Python Japanese morphological analyser needing no compiled dependencies, based on MeCab-IPADIC.
- **Good at:** Install anywhere with pip, including restricted environments.
- **Weak at:** Slower than compiled analysers; older IPADIC.
- **What people say:** A contributor added a progress indicator for building user dictionaries, which helps with large dictionary builds.
- **Links:** [Repo](https://github.com/mocobeta/janome)
- **Discussion:** [1](https://github.com/mocobeta/janome/pull/87)
- **Popularity:** 921 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Janome is a Japanese morphological analysis engine written in pure Python.” [source](https://github.com/mocobeta/janome)
- **Discussions that name it:** [1](https://github.com/mocobeta/janome/issues/104) · [2](https://github.com/mocobeta/janome/issues/26)

### Kiwi (kiwipiepy)

**library** · by Minchul Lee (bab2min) · language model about 34 MB params · needs about 0.3 GB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 (LGPL up to 0.23.2) · released 2016 · active

- **What it does:** C++ Korean morphological analyser with Sejong tagset, built-in typo correction, sentence splitting and bindings for Python, Java, Android, WASM, Go, Rust and more.
- **Good at:** Speed, low memory (about 280 MB), many bindings, typo-tolerant analysis.
- **Weak at:** README quotes about 87 percent on web text versus 94 percent on formal text; Sejong tagset only.
- **What people say:** A pull request to the Korean analyser lets models load through a custom reader function, extending model loading to C++, C API, Java and WASM builds.
- **Links:** [Repo](https://github.com/bab2min/Kiwi)
- **Discussion:** [1](https://github.com/bab2min/Kiwi/pull/224)
- **Popularity:** 816 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Kiwi는 빠른 속도와 범용적인 성능을 지향하는 한국어 형태소 분석기 라이브러리입니다. 한국어 처리에 관심 있는 사람이면 누구나 쉽게 사용할 수 있도록 오픈 소스로 공개 중이며, C++로 구현된 코어 라이브러리를 래핑하여 다양한 프로그래밍 언어에 사용할 수 있도록 준비 중입니다.” [source](https://github.com/bab2min/Kiwi)

### Lindera

**library** · by Lindera project (fork of kuromoji-rs) · needs about 0.3 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2020 · active

- **What it does:** Rust morphological analyser with IPADIC, UniDic, ko-dic and CC-CEDICT dictionaries and bindings for Python, Node, Ruby, PHP and WebAssembly.
- **Good at:** Single library for Japanese, Korean and Chinese; embeddable in Rust search engines and browsers.
- **Weak at:** Dictionary download step; fewer analysis features than Sudachi.
- **What people say:** Lindera is cited as one of the popular tokenizers for CJK text, alongside Jieba. One user is concerned that it loads the whole dictionary into memory, which is costly when only a few sentences need tokenizing with the large UniDic dictionary.
- **Links:** [Repo](https://github.com/lindera/lindera)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46245901) · [2](https://github.com/lindera/lindera/issues/437)
- **Popularity:** 713 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/lindera/lindera/pull/465)

### pymorphy3

**library** · by community (no-plagiarism) · n/a (dictionary-based) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · active

- **What it does:** Morphological analyser and inflection engine for Russian and Ukrainian, the continuation of pymorphy2.
- **Good at:** Fast lemmatisation and inflection with ambiguity handling.
- **Weak at:** Only Russian and Ukrainian; docs still hosted on the pymorphy2 site.
- **What people say:** One Hacker News thread points to it as the Python option for Russian morphological analysis, built on the OpenCorpora dictionary. Reported problems include wrong normal forms, such as 'счастья' lemmatised to 'счастие' rather than 'счастье', and a request for notice of dictionary updates, since rebuilding the dictionaries on Termux is cumbersome.
- **Links:** [Repo](https://github.com/no-plagiarism/pymorphy3)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44769786) · [2](https://github.com/no-plagiarism/pymorphy3/issues/42) · [3](https://github.com/no-plagiarism/pymorphy3/issues/41) · [4](https://github.com/no-plagiarism/pymorphy3/issues/14)
- **Popularity:** 153 GitHub stars · licence on record: MIT

### PyThaiNLP

**library** · by PyThaiNLP community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (code); CC0/CC-BY-4.0 (data and models) · released 2016 · active

- **What it does:** Thai NLP toolkit: sentence, word and subword segmentation, POS tagging, spelling correction, romanisation, IPA conversion and Thai-specific utilities.
- **Good at:** Thai tokenisation and romanisation.
- **Weak at:** Thai only.
- **What people say:** Recent pull requests add a Qwen3-0.6B language model option to pythainlp.lm, integrate Thai-NNER as a named-entity engine alongside thainer and wangchanberta, and split the noauto test suite into dependency-specific groups.
- **Links:** [Repo](https://github.com/PyThaiNLP/pythainlp)
- **Discussion:** [1](https://github.com/PyThaiNLP/pythainlp/pull/1217) · [2](https://github.com/PyThaiNLP/pythainlp/pull/1221) · [3](https://github.com/PyThaiNLP/pythainlp/pull/1290)
- **Popularity:** 1,177 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/PyThaiNLP/pythainlp/pull/1212) · [2](https://github.com/PyThaiNLP/pythainlp/pull/1216) · [3](https://github.com/PyThaiNLP/pythainlp/pull/1282)

### Stanza

**neural-model** · by Stanford NLP · per-language small models params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · active

- **What it does:** Neural pipeline for 60+ languages with tokenisation, multi-word token expansion, POS and morphological features, lemmas and dependency parsing trained on UD treebanks.
- **Good at:** Wide language coverage with consistent UD output.
- **Weak at:** Slower than dictionary analysers; per-language downloads.
- **What people say:** Users report Stanza making systematic morphological and UPOS tagging mistakes on some adversarial test sentences in several languages, and say some languages such as Bhojpuri have no pretrained package at all. Others ask for speaker-aware coreference and for more combined models.
- **Links:** [Repo](https://github.com/stanfordnlp/stanza)
- **Discussion:** [1](https://github.com/stanfordnlp/stanza/issues/1549) · [2](https://github.com/stanfordnlp/stanza/issues/1654) · [3](https://github.com/stanfordnlp/stanza/issues/1523) · [4](https://github.com/stanfordnlp/stanza/issues/1109)
- **Popularity:** 7,926 GitHub stars

### Sudachi.rs

**library** · by Works Applications · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021 · active

- **What it does:** Rust rewrite of Sudachi with CLI, Rust API and Python bindings (the new SudachiPy), split modes A/B/C and wakati output.
- **Good at:** Speed plus Sudachi's multi-granularity output.
- **Weak at:** v0.7 dictionary format change is unstable; dictionary is a separate download.
- **What people say:** A user found that words containing the full-width long-vowel mark (ー) were not picked up from the user dictionary and got split apart, while words without it worked.
- **Links:** [Repo](https://github.com/WorksApplications/sudachi.rs)
- **Discussion:** [1](https://github.com/WorksApplications/sudachi.rs/issues/229)
- **Popularity:** 496 GitHub stars · licence on record: Apache-2.0

### UDPipe

**library** · by Charles University (UFAL) · small per-language models params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MPL-2.0 (software); CC-BY-NC-SA-4.0 (models) · released 2016 · maintained

- **What it does:** Trainable tokeniser, tagger, lemmatiser and parser with models for nearly all UD treebanks and bindings for C++, Python, Java, C# and Perl.
- **Good at:** Tiny CPU pipelines and many languages.
- **Weak at:** Models are non-commercial; the page covers UDPipe 1 only.
- **What people say:** Practitioners recommend it as the best general solution they have found for POS tagging and parsing in many languages, since it ships pretrained models for most treebanks. A GitHub issue asks whether the UDPipe-Future Python code will be ported to C++ inside ufal/udpipe, which matters for the R package built on it.
- **Links:** [Repo](https://github.com/ufal/udpipe)
- **Discussion:** [1](https://news.ycombinator.com/item?id=13455925) · [2](https://github.com/ufal/udpipe/issues/74)
- **Popularity:** 426 GitHub stars · licence on record: MPL-2.0
- **Discussions that name it:** [1](https://github.com/ufal/udpipe/issues/8) · [2](https://github.com/ufal/udpipe/issues/102) · [3](https://github.com/ufal/udpipe/issues/12)

### Voikko (libvoikko, voikko-fi)

**library** · by Voikko project · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: see repository (licence not shown on page) · released 2006 · maintained

- **What it does:** Finnish morphology and spell-checking library with a large finite-state vocabulary.
- **Good at:** Finnish inflection and spelling.
- **Weak at:** Finnish only.
- **What people say:** Practitioners prefer LibreOffice for Finnish writing partly because of the Voikko plugin for proofreading. Others ask for a pre-compiled libvoikko.js so a VS Code spell-check extension can use it, and ask whether it is feasible as a Finnish analyser in Lucene.
- **Links:** [Repo](https://github.com/voikko/corevoikko)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9063651) · [2](https://news.ycombinator.com/item?id=26931599) · [3](https://github.com/voikko/corevoikko/issues/31)
- **Popularity:** 110 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=19280730) · [2](https://github.com/voikko/corevoikko/issues/17) · [3](https://github.com/voikko/corevoikko/issues/67)

### Zemberek-NLP

**library** · by Ahmet Aksoy and contributors · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2010 · maintained

- **What it does:** Java toolkit for Turkish: morphological analysis, disambiguation and generation, tokenisation, spell checking and language ID.
- **Good at:** The standard open Turkish analyser.
- **Weak at:** No NER model; README says not well tested for multi-threaded use.
- **What people say:** Users report build and runtime friction: a Maven protobuf plugin failure on Windows and an ANTLR ATN deserialisation error in the tokenisation module. Other reports flag 'yemeden' being analysed as unknown while a similar form is analysed correctly, and one notes that it can generate words as well as analyse them.
- **Links:** [Repo](https://github.com/ahmetaa/zemberek-nlp)
- **Discussion:** [1](https://github.com/ahmetaa/zemberek-nlp/issues/211) · [2](https://github.com/ahmetaa/zemberek-nlp/issues/230) · [3](https://github.com/ahmetaa/zemberek-nlp/issues/225) · [4](https://news.ycombinator.com/item?id=17756981)
- **Popularity:** 1,387 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Zemberek-NLP provides Natural Language Processing tools for Turkish.” [source](https://github.com/ahmetaa/zemberek-nlp)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Library is not well-tested for multi-threaded usage.” [source](https://github.com/ahmetaa/zemberek-nlp)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=19279207)

### jieba

**library** · by Sun Junyi (fxsjy) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2012 · stale

- **What it does:** Chinese word segmentation using a prefix dictionary, dynamic programming and an HMM for unknown words, with accurate, full and search modes and an optional Paddle mode.
- **Good at:** Instant, dependency-free Chinese segmentation; ports in many languages.
- **Weak at:** Dictionary-based accuracy is below neural segmenters; no clear recent releases.
- **Research note (no link, unverified):** Over 35k stars and 649 issues; widely used despite limited maintenance signals.
- **Links:** [Repo](https://github.com/fxsjy/jieba)
- **Popularity:** 35,267 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Accurate Mode attempts to cut the sentence into the most accurate segmentations, which is suitable for text analysis.” [source](https://github.com/fxsjy/jieba)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42982323) · [2](https://news.ycombinator.com/item?id=42981929) · [3](https://news.ycombinator.com/item?id=42937651) · [4](https://news.ycombinator.com/item?id=39194412)

### KoNLPy

**library** · by community (Lucy Park et al.) · needs about 1 GB of memory (estimate) · runs on cpu · licence: GPL · released 2014 · stale

- **What it does:** Python wrapper giving one interface to several Korean analysers (Hannanum, Kkma, Komoran, Okt, Mecab-ko).
- **Good at:** Comparing Korean analysers with one API.
- **Weak at:** GPL; most back-ends need a Java runtime; legacy CI badges; 138 open issues.
- **Research note (no link, unverified):** Large star count (1.5k) but the large backlog and legacy setup lead many users to Kiwi or Mecab-ko directly.
- **Links:** [Repo](https://github.com/konlpy/konlpy)
- **Popularity:** 1,490 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “KoNLPy is a Python package for natural language processing of the Korean language.” [source](https://github.com/konlpy/konlpy)
- **Discussions that name it:** [1](https://github.com/konlpy/konlpy/issues/76) · [2](https://github.com/konlpy/konlpy/issues/81) · [3](https://github.com/konlpy/konlpy/issues/353) · [4](https://github.com/konlpy/konlpy/issues/24)

### MeCab

**classical-method** · by Taku Kudo · n/a (CRF/lattice analyser with IPADIC or UniDic) params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: unknown from page (GPL/LGPL/BSD triple licence per project history) · released 2006 · stale

- **What it does:** The classic Japanese morphological analyser written in C++ that most other Japanese tools wrap or imitate.
- **Good at:** Very fast, tiny, many dictionaries.
- **Weak at:** Original repository shows little activity and no stated licence on the page; dictionary management is awkward.
- **Research note (no link, unverified):** Everyone wraps it (fugashi, mecab-python3) rather than using the original repo directly.
- **Links:** [Repo](https://github.com/taku910/mecab)
- **Popularity:** 1,114 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50143081) · [2](https://news.ycombinator.com/item?id=50136653) · [3](https://github.com/taku910/mecab/issues/79) · [4](https://github.com/taku910/mecab/issues/20)

### Open Korean Text (Okt)

**library** · by community (fork of Twitter korean-text) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2014 · stale

- **What it does:** Scala/Java Korean text normaliser, tokeniser, stemmer and phrase extractor with wrappers for Python and others; the Okt back-end in KoNLPy.
- **Good at:** Handling informal social-media Korean.
- **Weak at:** Slow upkeep; legacy Travis badge.
- **Research note (no link, unverified):** About 670 stars; mostly used through KoNLPy.
- **Links:** [Repo](https://github.com/open-korean-text/open-korean-text)
- **Popularity:** 667 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/open-korean-text/open-korean-text/pull/38) · [2](https://github.com/open-korean-text/open-korean-text/issues/19) · [3](https://github.com/open-korean-text/open-korean-text/pull/35)

### SudachiPy

**library** · by Works Applications · n/a (core dictionary about 70 MB) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019 · superseded

- **What it does:** Python Sudachi analyser with three split modes (A short, B middle, C named-entity-length units) and small, core and full dictionaries.
- **Good at:** Multi-granularity segmentation and normalised forms useful for search.
- **Weak at:** This repo archived March 2023; 0.6 and later live in Sudachi.rs.
- **Research note (no link, unverified):** Maintainers redirect to the Rust version, whose README tells users to pin exact versions because 0.7 changes the dictionary format.
- **Links:** [Repo](https://github.com/WorksApplications/SudachiPy)
- **Popularity:** 440 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/WorksApplications/SudachiPy/issues/148) · [2](https://github.com/WorksApplications/SudachiPy/issues/113)

## Where to watch

- github.com/WorksApplications
- github.com/polm
- github.com/bab2min/Kiwi
- r/LanguageTechnology
- r/LearnJapanese (tokeniser threads)
- Universal Dependencies project
