# Classic NLP pipelines

*Family: [Time series, tabular & classic ML](README.md) · 41 entries · maturity: mature · researched 2026-12-02*

Split text into tokens and sentences, tag parts of speech, find names, dates and PII, detect language, check grammar and extract keywords using small trained taggers, rules and dictionaries rather than a chat-sized language model.

**Uses:** tokenising and cleaning text before indexing or analysis; named-entity and PII detection and redaction; language identification of incoming text; spell and grammar checking offline; keyword and keyphrase extraction; date and quantity parsing; rule-based sentiment and information extraction

## State of play

spaCy remains the default production toolkit, with trained pipelines from tiny CPU models to a transformer variant, while NLTK, Stanza, Flair and the JVM stacks (OpenNLP, CoreNLP, Spark NLP) fill academic and enterprise niches. Several once-standard pieces have stopped moving: fastText's repository was archived in March 2024, Whoosh-era tools and jieba see few updates, and the maintainers of spaCy mostly field install and compatibility questions (wheels, Python versions, spacy-transformers pinning) rather than accuracy debates. The newer energy is in tools built for local use: Harper (Rust, offline grammar checking) positions itself as a far lighter alternative to LanguageTool, Presidio does PII redaction with spaCy plus rules, and Lingua gives accurate language detection without a neural model. Licences deserve care: YAKE is AGPL, CoreNLP is GPL, the popular fastText language-ID model is non-commercial, and spaCy per-language models can carry their own terms. All of this runs on CPU in well under 16 GB.

## What's still missing

No small permissively licensed open replacement for the non-commercial fastText language-ID model was checked here. Reddit and Hacker News threads were not reachable in this pass.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apache OpenNLP](#apache-opennlp) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [CLTK (Classical Language Toolkit)](#cltk-classical-language-toolkit) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [compromise and wink-nlp (JavaScript)](#compromise-and-wink-nlp-javascript) | library | 50 MB | ≤16 GB | browser, cpu, phone | MIT | active |
| [Duckling and dateparser](#duckling-and-dateparser) | library | 0.1 GB | ≤16 GB | cpu | Duckling: BSD; dateparser: BSD-3-Clause | maintained |
| [fastText language identification (Hub model)](#fasttext-language-identification-hub-model) | neural-model | 0.2 GB | ≤16 GB | cpu, phone, browser | CC BY-NC 4.0 (non-commercial) | maintained |
| [Flair](#flair) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [ftfy](#ftfy) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [fugashi (MeCab wrapper)](#fugashi-mecab-wrapper) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [Gensim](#gensim) | library | 0.5 GB | ≤16 GB | cpu | LGPL-2.1 | maintained |
| [HanLP](#hanlp) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [Harper](#harper) | tool-app | 50 MB | ≤16 GB | cpu, browser, apple | Apache-2.0 | active |
| [Hunspell and SymSpell](#hunspell-and-symspell) | library | 50 MB | ≤16 GB | cpu, phone, browser | Hunspell: MPL/GPL/LGPL tri-licence; SymSpell: MIT | active |
| [KeyBERT and keyphrase extractors](#keybert-and-keyphrase-extractors) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [LanguageTool](#languagetool) | tool-app | 2 GB | ≤16 GB | cpu | LGPL-2.1-or-later | active |
| [libpostal](#libpostal) | library | 2 GB | ≤16 GB | cpu | MIT | maintained |
| [Lingua (lingua-py, lingua-rs)](#lingua-lingua-py-lingua-rs) | library | 0.2 GB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [NLTK](#nltk) | library | 0.2 GB | ≤16 GB | cpu, apple, nvidia, amd | Apache-2.0 | maintained |
| [Presidio](#presidio) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [pyahocorasick](#pyahocorasick) | library | 50 MB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [pymorphy3](#pymorphy3) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [pySBD](#pysbd) | library | 50 MB | ≤16 GB | cpu | MIT | maintained |
| [PyTextRank](#pytextrank) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [RapidFuzz](#rapidfuzz) | library | 50 MB | ≤16 GB | cpu, apple, nvidia, amd, browser | MIT | active |
| [Rasa Open Source](#rasa-open-source) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [scikit-learn text feature extraction (TF-IDF, hashing, Naive Bayes)](#scikit-learn-text-feature-extraction-tf-idf-hashing-naive-bayes) | library | 0.1 GB | ≤16 GB | cpu, apple, nvidia, amd | BSD-3-Clause | active |
| [Snowball stemmers](#snowball-stemmers) | classical-method | 1 MB | ≤16 GB | cpu, browser, mcu | BSD-3-Clause | active |
| [spaCy](#spacy) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [spaCy trained pipelines (en_core_web_sm / md / lg / trf and others)](#spacy-trained-pipelines-en_core_web_sm--md--lg--trf-and-others) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, apple, phone | MIT (English pipelines); check each language pipeline | active |
| [Spark NLP](#spark-nlp) | library | 8 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Stanford CoreNLP](#stanford-corenlp) | library | 4 GB | ≤16 GB | cpu | GPL-3.0 (commercial licences available from Stanford) | maintained |
| [Stanza](#stanza) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [TextBlob](#textblob) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [UDPipe](#udpipe) | library | 0.2 GB | ≤16 GB | cpu | MPL-2.0 (models CC BY-NC-SA) | maintained |
| [VADER sentiment](#vader-sentiment) | classical-method | 10 MB | ≤16 GB | cpu, mcu | MIT | maintained |
| [Vale](#vale) | tool-app | 50 MB | ≤16 GB | cpu | MIT | active |
| [YAKE](#yake) | classical-method | 50 MB | ≤16 GB | cpu | AGPL-3.0 (commercial licence also offered) | maintained |
| [fastText (library)](#fasttext-library) | library | 0.1 GB | ≤16 GB | cpu, phone | MIT | superseded |
| [FlashText](#flashtext) | library | 50 MB | ≤16 GB | cpu | MIT | stale |
| [jieba](#jieba) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |
| [KoNLPy](#konlpy) | library | 0.5 GB | ≤16 GB | cpu | GPL-3.0-or-later | stale |
| [SudachiPy](#sudachipy) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### Apache OpenNLP

**library** · by Apache Software Foundation · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2011-11 (GitHub mirror) · active

- **What it does:** Java toolkit for tokenisation, sentence detection, POS, chunking, NER and language detection using maximum-entropy and perceptron models.
- **Good at:** NLP inside Java services with a permissive licence.
- **Weak at:** Models older and weaker than modern neural taggers.
- **What people say:** Most-commented GitHub issues (read this pass): "\[OPENNLP-758\] Unsupervised WSD techniques" (25 comments); "\[OPENNLP-757\] Supervised WSD techniques" (21 comments); "\[OPENNLP-801\] WSD should not include pre-processing" (17 comments).
- **Links:** [Repo](https://github.com/apache/opennlp)
- **Discussion:** [1](https://github.com/apache/opennlp/issues/1610) · [2](https://github.com/apache/opennlp/issues/1609)
- **Popularity:** 1,606 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The Apache OpenNLP library is a machine learning based toolkit for the processing of natural language text.” [source](https://github.com/apache/opennlp)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9283022) · [2](https://news.ycombinator.com/item?id=8837729) · [3](https://news.ycombinator.com/item?id=6540172)

### CLTK (Classical Language Toolkit)

**library** · by Kyle P. Johnson and contributors · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014-01 · maintained

- **What it does:** NLP toolkit for historical languages (Latin, Ancient Greek, Sanskrit, Old English and others) with tokenisers, lemmatisers, stopword lists and phonetic transcription.
- **Good at:** Research on ancient and medieval texts, where mainstream toolkits have no models.
- **Weak at:** Coverage varies by language; contributions-driven.
- **What people say:** The busiest issues are requests to add Sanskrit stopwords and IPA transcription for Greek.
- **Links:** [Repo](https://github.com/cltk/cltk)
- **Discussion:** [1](https://github.com/cltk/cltk/issues/359) · [2](https://github.com/cltk/cltk/issues/313) · [3](https://github.com/cltk/cltk/issues/492)
- **Popularity:** 929 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The Classical Language Toolkit (CLTK) is a Python library offering natural language processing (NLP) for pre-modern languages.” [source](https://github.com/cltk/cltk)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The Classical Language Toolkit (CLTK) is a Python library offering natural language processing (NLP) for pre-modern languages.” [source](https://github.com/cltk/cltk)
- **Discussions that name it:** [1](https://github.com/cltk/cltk/pull/890)

### compromise and wink-nlp (JavaScript)

**library** · by Spencer Kelly; GRAYPE Systems · needs about 50 MB of memory (estimate) · runs on browser, cpu, phone · licence: MIT · released 2011-07 · active

- **What it does:** In-browser or Node NLP libraries for tagging, entity matching and text transforms using small rule and dictionary models.
- **Good at:** NLP on the client with a tiny download.
- **Weak at:** English-centric and shallow compared with spaCy.
- **What people say:** Most-commented GitHub issues (read this pass): "Software shouldn't guess gender" (102 comments); ""Feauture" request: TypeScript definition file" (52 comments); "Coreference Resolution" (29 comments).
- **Links:** [Repo](https://github.com/spencermountain/compromise) · [Home](https://github.com/winkjs/wink-nlp)
- **Discussion:** [1](https://github.com/spencermountain/compromise/issues/117) · [2](https://github.com/spencermountain/compromise/issues/162)
- **Popularity:** 12,179 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/spencermountain/compromise/issues/565) · [2](https://github.com/spencermountain/compromise/issues/49) · [3](https://github.com/spencermountain/compromise/issues/765)

### Duckling and dateparser

**library** · by Meta; Scrapinghub · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Duckling: BSD; dateparser: BSD-3-Clause · released 2014-11 · maintained

- **What it does:** Rule-based parsers that turn text like 'next Friday at 3pm' or 'two hundred dollars' into structured dates, times, durations and quantities.
- **Good at:** Deterministic extraction of dates and numbers with locales.
- **Weak at:** Duckling is Haskell and fiddly to deploy; dateparser can be slow and ambiguous with day/month order.
- **What people say:** Most-commented GitHub issues (read this pass): "Improve language detection" (41 comments); "dateparser not able to parse things like next tuesday." (22 comments); "Improving language detection" (17 comments).
- **Links:** [Repo](https://github.com/scrapinghub/dateparser) · [Home](https://github.com/meta/duckling)
- **Discussion:** [1](https://github.com/scrapinghub/dateparser/issues/612) · [2](https://github.com/scrapinghub/dateparser/issues/573)
- **Popularity:** 2,866 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/scrapinghub/dateparser/pull/932) · [2](https://github.com/scrapinghub/dateparser/pull/945) · [3](https://github.com/scrapinghub/dateparser/pull/638)

### fastText language identification (Hub model)

**neural-model** · by Meta AI · n/a (linear model) params · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, browser · licence: CC BY-NC 4.0 (non-commercial) · released 2023 · maintained

- **What it does:** Language identifier covering hundreds of languages, distributed on the Hub with demo spaces such as a language-ID leaderboard.
- **Good at:** Fast language tagging of web text on CPU.
- **Weak at:** Non-commercial licence; short or code-mixed text is harder.
- **What people say:** Users call fastText fast and good at language identification, and some recommend it for high-volume work on CPU. One user found the GitHub project appears archived and asked for a maintained alternative with similar CPU cost.
- **Links:** [Hugging Face](https://huggingface.co/facebook/fasttext-language-identification)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27615474) · [2](https://news.ycombinator.com/item?id=40726901) · [3](https://news.ycombinator.com/item?id=22232022)
- **Popularity:** 288 Hugging Face likes · 334,243 recent downloads · licence on record: cc-by-nc-4.0

### Flair

**library** · by Zalando Research / Humboldt University (flairNLP) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2018-06 · maintained

- **What it does:** PyTorch sequence-labelling framework with stacked contextual embeddings and downloadable NER, POS and chunking models.
- **Good at:** Higher-accuracy NER than classic CRF taggers when you accept a larger model.
- **Weak at:** Heavier and slower than spaCy small pipelines; release cadence is modest.
- **Research note (no link, unverified):** The pre-trained flair English and German NER models are among the most downloaded token-classification repos (the large German NER model has over a million downloads), so people use them in practice.
- **Links:** [Hugging Face](https://huggingface.co/flair/ner-english-large) · [Repo](https://github.com/flairNLP/flair)
- **Popularity:** 14,400 GitHub stars · 54 Hugging Face likes · 58,168 recent downloads

### ftfy

**library** · by Robyn Speer (rspeer) · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2012-08 · maintained

- **What it does:** Fixes mojibake and other Unicode text glitches by detecting how text was mis-decoded.
- **Good at:** Cleaning scraped text before any NLP.
- **Weak at:** Heuristic; cannot repair already-lost data.
- **What people say:** Threads ask for detecting mix-ups between two single-byte encodings and report trouble with Arabic text.
- **Links:** [Repo](https://github.com/rspeer/python-ftfy)
- **Discussion:** [1](https://github.com/rspeer/python-ftfy/issues/18) · [2](https://github.com/rspeer/python-ftfy/issues/107) · [3](https://github.com/rspeer/python-ftfy/issues/131)
- **Popularity:** 4,067 GitHub stars

### fugashi (MeCab wrapper)

**library** · by Paul O'Leary McCann (polm) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-10 · maintained

- **What it does:** Cython wrapper around the MeCab Japanese morphological analyser, the standard tokenizer behind many Japanese NLP tools.
- **Good at:** Fast Japanese tokenisation with UniDic or IPAdic dictionaries.
- **Weak at:** Setup (dictionary, Windows DLLs) is the main trouble.
- **What people say:** Top issues: cleaning up setup.py, Windows DLL oddities and a 'could not create Tagger' error.
- **Links:** [Repo](https://github.com/polm/fugashi)
- **Discussion:** [1](https://github.com/polm/fugashi/issues/49) · [2](https://github.com/polm/fugashi/issues/33) · [3](https://github.com/polm/fugashi/issues/12)
- **Popularity:** 538 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49312152) · [2](https://github.com/polm/fugashi/pull/104)

### Gensim

**library** · by Radim Rehurek / RARE Technologies and community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 · released 2011-02 · maintained

- **What it does:** Streaming-corpus library for Word2Vec, FastText, Doc2Vec, LSI, LDA and similarity search with memory-independent training.
- **Good at:** Training word embeddings and topic models on corpora larger than memory.
- **Weak at:** Slower release cadence (last tagged October 2025); numpy and Python compatibility breaks have repeatedly appeared.
- **What people say:** The top issue is numpy 1.19.2 being incompatible with gensim 4.1.0 (60 comments). Other busy threads ask why Doc2Vec and word2vec do not use all CPU cores and report stuck LSI workers.
- **Links:** [Repo](https://github.com/piskvorky/gensim)
- **Discussion:** [1](https://github.com/piskvorky/gensim/issues?q=is%3Aissue+sort%3Acomments-desc)
- **Popularity:** 16,521 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9716128) · [2](https://news.ycombinator.com/item?id=9385772) · [3](https://news.ycombinator.com/item?id=9048921)

### HanLP

**library** · by Han He (hankcs) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2014-10 · maintained

- **What it does:** Multilingual NLP toolkit with tokenisation, tagging, parsing, NER and semantic tasks, with strong Chinese support.
- **Good at:** Chinese pipelines with pretrained models in one API.
- **Weak at:** Some models are heavier or served via an online API.
- **What people say:** Most-commented GitHub issues (read this pass): "python 调用时候出现的乱码问题" (38 comments); "默认的繁体转换好奇怪" (35 comments); "使用solr搜索分词后的结果搜不到，麻烦解答一下。" (35 comments).
- **Links:** [Repo](https://github.com/hankcs/HanLP)
- **Discussion:** [1](https://github.com/hankcs/HanLP/issues/101) · [2](https://github.com/hankcs/HanLP/issues/276)
- **Popularity:** 36,549 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/hankcs/HanLP/issues/496) · [2](https://github.com/hankcs/HanLP/issues/55) · [3](https://github.com/hankcs/HanLP/issues/1618)

### Harper

**tool-app** · by Automattic · needs about 50 MB of memory (estimate) · runs on cpu, browser, apple · licence: Apache-2.0 · released 2023-10 · active

- **What it does:** Offline English grammar checker in Rust with a language server for VS Code, Neovim, Helix, Emacs, Zed and Obsidian, plus a WebAssembly build.
- **Good at:** Instant, private grammar checks in editors with tiny memory use.
- **Weak at:** English only; far fewer rules than LanguageTool.
- **Research note (no link, unverified):** The author claims it lints in milliseconds on under a fiftieth of LanguageTool's memory; those are the project's own claims and not independently checked here.
- **Links:** [Repo](https://github.com/Automattic/harper)
- **Popularity:** 18,134 GitHub stars · licence on record: Apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Harper currently only supports English, but the core is extensible to support other languages, so we welcome contributions that allow for other language support.” [source](https://github.com/Automattic/harper)
- **Discussions that name it:** [1](https://github.com/Automattic/harper/issues/2654)

### Hunspell and SymSpell

**library** · by Hunspell community / Wolf Garbe · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: Hunspell: MPL/GPL/LGPL tri-licence; SymSpell: MIT · released 2014 · active

- **What it does:** Hunspell is the dictionary spell checker inside many browsers and office suites; SymSpell is a very fast edit-distance spelling correction and fuzzy matching algorithm.
- **Good at:** Offline spell checking and lookup-based correction in milliseconds.
- **Weak at:** Context-free: they do not know which valid word is wrong in context.
- **What people say:** Most-commented GitHub issues (read this pass): "ICONV issues for ne" (22 comments); "Suffixes (in hu-HU) not handled correctly" (17 comments); "`const char *get_wordchars()` is missing for v1.4 compatibility" (17 comments).
- **Links:** [Repo](https://github.com/hunspell/hunspell) · [Home](https://github.com/wolfgarbe/SymSpell)
- **Discussion:** [1](https://github.com/hunspell/hunspell/issues/366) · [2](https://github.com/hunspell/hunspell/issues/403)
- **Popularity:** 2,633 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=25790711) · [2](https://news.ycombinator.com/item?id=25790531) · [3](https://github.com/hunspell/hunspell/issues/406)

### KeyBERT and keyphrase extractors

**neural-model** · by Maarten Grootendorst; ml6team · about 100M encoder (RoBERTa-class for the ml6team token tagger) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2020-10 · maintained

- **What it does:** KeyBERT picks phrases whose embeddings are close to the document; the ml6team keyphrase-extraction models tag keyphrase tokens directly with a fine-tuned transformer.
- **Good at:** Semantic keyphrases beyond simple frequency counting.
- **Weak at:** Needs an embedding or token-classification model; English-focused checkpoints.
- **What people say:** Users call KeyBERT an amazing tool for keyword extraction. Common friction points are running it on a GPU for large corpora, such as about 20k journal abstracts, and outdated default OpenAI model settings in its KeyLLM wrapper.
- **Links:** [Hugging Face](https://huggingface.co/ml6team/keyphrase-extraction-kbir-inspec) · [Repo](https://github.com/MaartenGr/KeyBERT)
- **Discussion:** [1](https://github.com/MaartenGr/KeyBERT/issues/187) · [2](https://github.com/MaartenGr/KeyBERT/issues/108)
- **Popularity:** 4,225 GitHub stars · 134 Hugging Face likes · 83,699 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “Keyphrase extraction models are transformer models fine-tuned as a token classification problem where each word in the document is classified as being part of a keyphrase or not.” “KBIR or Keyphrase Boundary Infilling with Replacement is a pre-trained model which utilizes a multi-task learning setup for optimizing a combined loss of Masked Language Modeling (MLM), Keyphrase Boundary Infilling (KBI) and Keyphrase Replacement Classification (KRC).” [source](https://huggingface.co/ml6team/keyphrase-extraction-kbir-inspec)

### LanguageTool

**tool-app** · by LanguageTool community / LanguageTooler GmbH · needs about 2 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1-or-later · released 2013-08 (GitHub) · active

- **What it does:** Java proofreader with rules in 25+ languages that finds grammar, style and spelling issues a plain spell checker misses; can be self-hosted as a server.
- **Good at:** Multilingual grammar checking driven by hand-written rules.
- **Weak at:** Harper's author describes it as needing gigabytes of RAM and a very large n-gram dataset for best results (a competitor's claim).
- **Research note (no link, unverified):** About 2.1k open issues on a repository with 15k stars; its rule-contribution model is the main way coverage improves.
- **Links:** [Repo](https://github.com/languagetool-org/languagetool)
- **Popularity:** 15,322 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9715472) · [2](https://github.com/languagetool-org/languagetool/issues/8012) · [3](https://github.com/languagetool-org/languagetool/issues/6942)

### libpostal

**library** · by Al Barrentine / OpenVenues · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2015-03 · maintained

- **What it does:** C library with a statistical model trained on OpenStreetMap and other data to parse and normalise street addresses in many countries.
- **Good at:** International address parsing without calling a geocoder.
- **Weak at:** Needs roughly 2 GB of model data; some country/language splits parse oddly.
- **What people say:** Long threads ask to split data files by country and language and report odd parsing of Russian addresses.
- **Links:** [Repo](https://github.com/openvenues/libpostal)
- **Discussion:** [1](https://github.com/openvenues/libpostal/issues/132) · [2](https://github.com/openvenues/libpostal/issues/138) · [3](https://github.com/openvenues/libpostal/issues/352)
- **Popularity:** 4,932 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This library helps convert the free-form addresses that humans use into clean normalized forms suitable for machine comparison and full-text indexing.” [source](https://github.com/openvenues/libpostal)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44509591) · [2](https://news.ycombinator.com/item?id=44508483) · [3](https://news.ycombinator.com/item?id=44506687) · [4](https://news.ycombinator.com/item?id=44506770)

### Lingua (lingua-py, lingua-rs)

**library** · by Peter M. Stahl · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2020-06 · active

- **What it does:** Statistical n-gram language detector for Python and Rust that also works on short strings and can run offline with selected languages loaded.
- **Good at:** Accurate detection for short phrases and mixed-language text without a neural model.
- **Weak at:** Memory grows with the number of languages loaded.
- **What people say:** Most-commented GitHub issues (read this pass): "Support Python 3.13" (15 comments); "Luxembourgish" (14 comments); "`compute_language_confidence_values_in_parallel` crashes with big dataset" (11 comments).
- **Links:** [Repo](https://github.com/pemistahl/lingua-py)
- **Discussion:** [1](https://github.com/pemistahl/lingua-py/issues/239) · [2](https://github.com/pemistahl/lingua-py/issues/155)
- **Popularity:** 1,824 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/pemistahl/lingua-py/issues/209)

### NLTK

**library** · by NLTK project · needs about 0.2 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: Apache-2.0 · released 2009-09 · maintained

- **What it does:** Teaching-oriented Python toolkit with tokenisers, stemmers, taggers, parsers, WordNet and corpora access.
- **Good at:** Learning NLP concepts and quick stemming, tokenising and WordNet lookups.
- **Weak at:** Slow and dated against spaCy for production; needs separate data downloads.
- **What people say:** Most-commented GitHub issues (read this pass): "Remote code execution vulnerability in NLTK" (95 comments); "Failed to download NLTK data: HTTP ERROR 405 / 403" (54 comments); "nltk version 3.8.2 is no longer available on PyPi" (47 comments).
- **Links:** [Repo](https://github.com/nltk/nltk)
- **Discussion:** [1](https://github.com/nltk/nltk/issues/3266) · [2](https://github.com/nltk/nltk/issues/1787)
- **Popularity:** 14,776 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9901005) · [2](https://news.ycombinator.com/item?id=9900241) · [3](https://news.ycombinator.com/item?id=9955176)

### Presidio

**library** · by Microsoft (now data-privacy-stack) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-05 · active

- **What it does:** PII detection and anonymisation for text, images and structured data combining NER, regular expressions, checksums and rules, usable from Python, Docker or Kubernetes.
- **Good at:** Self-hosted redaction of names, card numbers, phone numbers and similar before data leaves your machine.
- **Weak at:** The project itself warns it cannot guarantee it finds all sensitive data.
- **What people say:** Most-commented GitHub issues (read this pass): "ValueError: NLP engine 'transformers' is not available." (28 comments); "Filter recognizers based on locale/country" (22 comments); "Need Guidance! How to make presidio work with DataFrames with multiple col…" (21 comments).
- **Links:** [Repo](https://github.com/data-privacy-stack/presidio)
- **Discussion:** [1](https://github.com/data-privacy-stack/presidio/issues/1239) · [2](https://github.com/data-privacy-stack/presidio/issues/1328)
- **Popularity:** 12,168 GitHub stars · licence on record: MIT

### pyahocorasick

**library** · by Wojciech Muła · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2013-05 · maintained

- **What it does:** C extension implementing the Aho-Corasick automaton for finding many fixed strings in one pass.
- **Good at:** Large dictionary matching with predictable speed.
- **Weak at:** Pickling and Windows install issues have been recurring.
- **What people say:** Most-commented issues are an invalid pickle error for a saved automaton, a failed Windows install and a request for a longest-match iterator.
- **Links:** [Repo](https://github.com/WojciechMula/pyahocorasick)
- **Discussion:** [1](https://github.com/WojciechMula/pyahocorasick/issues/50) · [2](https://github.com/WojciechMula/pyahocorasick/issues/51) · [3](https://github.com/WojciechMula/pyahocorasick/issues/21)
- **Popularity:** 1,139 GitHub stars · licence on record: BSD-3-Clause
- **When to use it, from the project's page** (picked by a model, not rewritten): “Then search all occurrences of the keys (the needles) in an input string (our haystack).” [source](https://github.com/WojciechMula/pyahocorasick)

### pymorphy3

**library** · by Community (no-plagiarism) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-10 · maintained

- **What it does:** Dictionary-based morphological analyser and inflection engine for Russian and Ukrainian, successor to pymorphy2.
- **Good at:** Lemmatising and inflecting Russian text without a neural model.
- **Weak at:** Ambiguous words get wrong lemmas.
- **What people say:** Russian-language issues report wrong lemmas for individual words and ask for notices when the dictionary updates.
- **Links:** [Repo](https://github.com/no-plagiarism/pymorphy3)
- **Discussion:** [1](https://github.com/no-plagiarism/pymorphy3/issues/42) · [2](https://github.com/no-plagiarism/pymorphy3/issues/14) · [3](https://github.com/no-plagiarism/pymorphy3/issues/41)
- **Popularity:** 153 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44769786)

### pySBD

**library** · by Nipun Sadvilkar · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2017-06 · maintained

- **What it does:** Rule-based sentence boundary disambiguation for many languages, usable as a spaCy component.
- **Good at:** Splitting messy text into sentences without a model download.
- **Weak at:** Rules miss odd punctuation; last push 2024.
- **What people say:** Issues report trailing question marks swallowed, a hang on some input and wrong span offsets.
- **Links:** [Repo](https://github.com/nipunsadvilkar/pySBD)
- **Discussion:** [1](https://github.com/nipunsadvilkar/pySBD/issues/39) · [2](https://github.com/nipunsadvilkar/pySBD/issues/76) · [3](https://github.com/nipunsadvilkar/pySBD/issues/49)
- **Popularity:** 943 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This project is a direct port of ruby gem - Pragmatic Segmenter which provides rule-based sentence boundary detection.” [source](https://github.com/nipunsadvilkar/pySBD)
- **Discussions that name it:** [1](https://github.com/nipunsadvilkar/pySBD/pull/70) · [2](https://github.com/nipunsadvilkar/pySBD/pull/114)

### PyTextRank

**library** · by Derwen (Paco Nathan) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2016-10 · maintained

- **What it does:** spaCy pipeline component implementing TextRank graph-based phrase extraction and extractive summarisation.
- **Good at:** Keyphrases and extractive summaries inside an existing spaCy pipeline.
- **Weak at:** Extractive only; last tagged release in 2024.
- **What people say:** Most-commented GitHub issues (read this pass): "Example file throws KeyError: 1255" (17 comments); "using "noun_chunks" from custom extension" (11 comments); "A question on keyphrases that are subsets of others and overlapping `Spans`" (11 comments).
- **Links:** [Repo](https://github.com/DerwenAI/pytextrank)
- **Discussion:** [1](https://github.com/DerwenAI/pytextrank/issues/47) · [2](https://github.com/DerwenAI/pytextrank/issues/54)
- **Popularity:** 2,216 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=12634010) · [2](https://github.com/DerwenAI/pytextrank/issues/193) · [3](https://github.com/DerwenAI/pytextrank/issues/42)

### RapidFuzz

**library** · by Max Bachmann · needs about 50 MB of memory (estimate) · runs on cpu, apple, nvidia, amd, browser · licence: MIT · released 2020-02 · active

- **What it does:** C++-backed Python library for fuzzy string matching (Levenshtein, Jaro-Winkler, token-set ratios) and bulk process.extract lookups.
- **Good at:** Deduplicating names and matching messy strings fast; drop-in for FuzzyWuzzy.
- **Weak at:** String similarity only, no semantics; occasional wheel and CPU-instruction problems.
- **What people say:** Busiest issues are an 'illegal hardware instruction' on import, a debugger exiting on load after a 3.14 update and a suggestion for many-to-many matching.
- **Links:** [Repo](https://github.com/rapidfuzz/RapidFuzz)
- **Discussion:** [1](https://github.com/rapidfuzz/RapidFuzz/issues/383) · [2](https://github.com/rapidfuzz/RapidFuzz/issues/454) · [3](https://github.com/rapidfuzz/RapidFuzz/issues/51)
- **Popularity:** 4,234 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41187129) · [2](https://news.ycombinator.com/item?id=26259678) · [3](https://news.ycombinator.com/item?id=22736207)

### Rasa Open Source

**library** · by Rasa · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2016-10 · maintained

- **What it does:** Open-source conversational-assistant framework with intent classification, entity extraction and dialogue management trained from your examples; the vendor's focus has shifted to a commercial product.
- **Good at:** Fully on-premise rule-plus-ML chatbots.
- **Weak at:** Heavy dependencies and a diminishing open edition.
- **What people say:** Older threads ask for a simple REST NLU API, report cancelled-future errors and discuss getting it to run on a Raspberry Pi 4.
- **Links:** [Repo](https://github.com/RasaHQ/rasa)
- **Discussion:** [1](https://github.com/RasaHQ/rasa/issues/1863) · [2](https://github.com/RasaHQ/rasa/issues/4047) · [3](https://github.com/RasaHQ/rasa/issues/4603)
- **Popularity:** 21,406 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Rasa is an open source machine learning framework for automating text and voice-based conversations.” “Rasa helps you build contextual assistants that can handle layered conversations with lots of back-and-forth.” [source](https://github.com/RasaHQ/rasa)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44328108) · [2](https://news.ycombinator.com/item?id=35860122) · [3](https://news.ycombinator.com/item?id=13315708)

### scikit-learn text feature extraction (TF-IDF, hashing, Naive Bayes)

**library** · by scikit-learn developers · needs about 0.1 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: BSD-3-Clause · released 2010 · active

- **What it does:** Bag-of-words, TF-IDF and hashing vectorisers with linear and Naive Bayes classifiers: the standard classic baseline for text classification and clustering.
- **Good at:** Strong, fast, explainable text classifiers trained in seconds on a laptop.
- **Weak at:** No word order or meaning beyond n-grams.
- **Links:** [Repo](https://github.com/scikit-learn/scikit-learn) · [Home](https://scikit-learn.org/stable/modules/feature_extraction.html)
- **Popularity:** 68,451 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50721950)

### Snowball stemmers

**classical-method** · by Snowball project (Martin Porter, Richard Boulton) · needs about 1 MB of memory (estimate) · runs on cpu, browser, mcu · licence: BSD-3-Clause · released 2013-02 (GitHub) · active

- **What it does:** Compiler and algorithms for rule-based stemmers in dozens of languages, embedded in Lucene, Tantivy, SQLite and others.
- **Good at:** Cheap, predictable word normalisation for search.
- **Weak at:** Crude compared with lemmatisation; over- and under-stemming.
- **What people say:** Most-commented GitHub issues (read this pass): "Swedish stemmer" (27 comments); "Handle x plural forms for French" (22 comments); "KeyError: "Stemming algorithm 'porter' not found" on version 3.0.0 of the …" (21 comments).
- **Links:** [Repo](https://github.com/snowballstem/snowball)
- **Discussion:** [1](https://github.com/snowballstem/snowball/issues/47) · [2](https://github.com/snowballstem/snowball/issues/91)
- **Popularity:** 900 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8845217) · [2](https://news.ycombinator.com/item?id=41208236) · [3](https://news.ycombinator.com/item?id=32106720) · [4](https://news.ycombinator.com/item?id=32105844)

### spaCy

**library** · by Explosion · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2014-07 · active

- **What it does:** Industrial NLP library with tokeniser, tagger, dependency parser, NER, lemmatiser, rule matchers and a trainable pipeline system covering 70+ languages.
- **Good at:** Fast production pipelines on CPU, rule-plus-model hybrids and custom NER training.
- **Weak at:** Install and version friction (wheel builds, Python-version support, spacy-transformers pinning); newer Python versions lag.
- **What people say:** The most-voted discussion is a Windows wheel build failure for blis, with other threads on Python 3.12 to 3.15 support, spacy-transformers breaking with newer transformers, thread safety in cloud functions and per-language label inconsistencies. One recent thread has users feeding spaCy dependency parses into LLM prompts.
- **Links:** [Repo](https://github.com/explosion/spaCy)
- **Discussion:** [1](https://github.com/explosion/spaCy/discussions) · [2](https://github.com/explosion/spaCy/discussions/13691)
- **Popularity:** 34,112 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9736154) · [2](https://news.ycombinator.com/item?id=9470772)

### spaCy trained pipelines (en_core_web_sm / md / lg / trf and others)

**neural-model** · by Explosion · sm ~12M; trf is transformer-based params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: MIT (English pipelines); check each language pipeline · released 2017-03 · active

- **What it does:** Ready-made tagger, parser, lemmatiser and NER packages per language; the sm to lg tiers trade size for vectors and the trf tier uses a transformer for accuracy.
- **Good at:** General-purpose English entity and syntax tagging on a laptop CPU.
- **Weak at:** Entity types are fixed (news-style); domain text needs fine-tuning; users report per-language date and POS quirks.
- **What people say:** A thread reports date detection problems with es-core-news-lg v3.8.0 and another wrong POS tags for English possessive adjectives. The English models are downloaded from the Hub in the tens of thousands per month.
- **Links:** [Hugging Face](https://huggingface.co/spacy/en_core_web_sm) · [Home](https://spacy.io/models)
- **Discussion:** [1](https://github.com/explosion/spaCy/discussions)
- **Popularity:** 69 Hugging Face likes · 11,387 recent downloads · licence on record: mit

### Spark NLP

**library** · by John Snow Labs · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2017-09 · active

- **What it does:** NLP annotators and pretrained pipelines that run on Apache Spark, scaling classic pipelines across a cluster.
- **Good at:** Large batch NLP in a Spark environment.
- **Weak at:** Spark and JVM overhead for a single machine; the vendor's healthcare models are a paid product.
- **What people say:** Most-commented GitHub issues (read this pass): "spark-nlp won't download pretrained model on Hadoop Cluster" (39 comments); "TypeError: 'JavaPackage' object is not callable" (32 comments); "Version Compatibility between sparkNLP 2.5.3 and spark 2.3.x" (28 comments).
- **Links:** [Repo](https://github.com/JohnSnowLabs/spark-nlp)
- **Discussion:** [1](https://github.com/JohnSnowLabs/spark-nlp/issues/5676) · [2](https://github.com/JohnSnowLabs/spark-nlp/issues/232)
- **Popularity:** 4,159 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35191688)

### Stanford CoreNLP

**library** · by Stanford NLP Group · needs about 4 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 (commercial licences available from Stanford) · released 2013-06 · maintained

- **What it does:** Java suite for tokenising, POS, NER, parsing, coreference and sentiment, run as a library or HTTP server.
- **Good at:** Rule- and statistics-based analysis with wide language coverage via models.
- **Weak at:** GPL licence and memory-hungry server; superseded for most new projects by Stanza and spaCy.
- **What people say:** Most-commented GitHub issues (read this pass): "An Issue in importing StanfordCoreNLP library in an Android Studio project" (52 comments); "Using newly trained model of clarkkev/deep-coref in Stanford neural coref …" (36 comments); "Could the project switch to using log4j for logs?" (33 comments).
- **Links:** [Repo](https://github.com/stanfordnlp/CoreNLP)
- **Discussion:** [1](https://github.com/stanfordnlp/CoreNLP/issues/623) · [2](https://github.com/stanfordnlp/CoreNLP/issues/1086)
- **Popularity:** 10,130 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Stanford CoreNLP provides a set of natural language analysis tools written in Java.” [source](https://github.com/stanfordnlp/CoreNLP)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9341710) · [2](https://news.ycombinator.com/item?id=8942946) · [3](https://github.com/stanfordnlp/CoreNLP/pull/458)

### Stanza

**library** · by Stanford NLP Group · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2017-09 · active

- **What it does:** PyTorch pipeline covering 60+ languages with tokenisation, lemmas, POS, dependency parsing and NER, plus a client for Java CoreNLP and newer biomedical English models.
- **Good at:** Multilingual syntactic analysis trained on Universal Dependencies treebanks.
- **Weak at:** Slower and heavier than spaCy; models downloaded per language.
- **What people say:** Models are hosted on the Hugging Face hub under the stanfordnlp organisation and updated through late 2026. Most-commented GitHub issues (read this pass): "Stanza errors across 7 languages (DE, EN, ES, FR, IT, KA, RU) - this threa…" (150 comments); "bhojpuri (bho): POS model support" (88 comments); "Is there a way to feed speaker information to the coref processor?" (69 comments).
- **Links:** [Hugging Face](https://huggingface.co/stanfordnlp/stanza-en) · [Repo](https://github.com/stanfordnlp/stanza)
- **Discussion:** [1](https://github.com/stanfordnlp/stanza/issues/1549) · [2](https://github.com/stanfordnlp/stanza/issues/1654)
- **Popularity:** 7,926 GitHub stars · 17 Hugging Face likes · 21,096 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Stanza is a collection of accurate and efficient tools for the linguistic analysis of many human languages.” [source](https://huggingface.co/stanfordnlp/stanza-en)
- **Discussions that name it:** [1](https://github.com/stanfordnlp/stanza/issues/1523)

### TextBlob

**library** · by Steven Loria · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2013-06 · maintained

- **What it does:** Simple wrapper over NLTK and Pattern for sentiment, POS tagging, noun-phrase extraction and translation helpers.
- **Good at:** Beginner-friendly one-liners.
- **Weak at:** Shallow models; not for production accuracy.
- **What people say:** Most-commented GitHub issues (read this pass): "HTTP Error 503: Service Unavailable while using detect_language() and tran…" (21 comments); "Language Detection Not Working (HTTP Error 503: Service Unavailable)" (20 comments); "ModuleNotFoundError: No module named '_sqlite3'" (17 comments).
- **Links:** [Repo](https://github.com/sloria/TextBlob)
- **Discussion:** [1](https://github.com/sloria/TextBlob/issues/215) · [2](https://github.com/sloria/TextBlob/issues/137)
- **Popularity:** 9,556 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “TextBlob is a Python library for processing textual data.” [source](https://github.com/sloria/TextBlob)
- **When to use it, from the project's page** (picked by a model, not rewritten): “It provides a simple API for diving into common natural language processing (NLP) tasks such as part-of-speech tagging, noun phrase extraction, sentiment analysis, classification, and more.” [source](https://github.com/sloria/TextBlob)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9737129) · [2](https://news.ycombinator.com/item?id=8943490) · [3](https://github.com/sloria/TextBlob/issues/401) · [4](https://github.com/sloria/TextBlob/issues/99)

### UDPipe

**library** · by Charles University (ÚFAL) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MPL-2.0 (models CC BY-NC-SA) · released 2016-01 · maintained

- **What it does:** Trainable C++ pipeline for tokenising, tagging, lemmatising and dependency parsing with Universal Dependencies models in many languages.
- **Good at:** Light, fast multilingual UD parsing from a command line or binding.
- **Weak at:** Pretrained models carry a non-commercial share-alike licence.
- **What people say:** Most-commented GitHub issues (read this pass): "congratulations on udpipe-future" (30 comments); "\[OS X\] pip install, fatal error: 'atomic' file not found" (28 comments); "address sanitiser issues when using ufal::udpipe::model::load" (25 comments).
- **Links:** [Repo](https://github.com/ufal/udpipe)
- **Discussion:** [1](https://github.com/ufal/udpipe/issues/74) · [2](https://github.com/ufal/udpipe/issues/8)
- **Popularity:** 426 GitHub stars · licence on record: MPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=13455925) · [2](https://github.com/ufal/udpipe/issues/102)

### VADER sentiment

**classical-method** · by C.J. Hutto and Eric Gilbert · needs about 10 MB of memory (estimate) · runs on cpu, mcu · licence: MIT · released 2014-11 · maintained

- **What it does:** Lexicon and rule-based sentiment scorer tuned for short social-media text, handling negation, emphasis and emoticons.
- **Good at:** Instant sentiment scoring without any model.
- **Weak at:** English only; misses sarcasm and domain vocabulary.
- **What people say:** Most-commented GitHub issues (read this pass): "ImportError: cannot import name sentiment" (29 comments); ""To die for" misinterpreted" (7 comments); "syntax error" (6 comments).
- **Links:** [Repo](https://github.com/cjhutto/vaderSentiment)
- **Discussion:** [1](https://github.com/cjhutto/vaderSentiment/issues/8) · [2](https://github.com/cjhutto/vaderSentiment/issues/67)
- **Popularity:** 5,108 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “VADER (Valence Aware Dictionary and sEntiment Reasoner) is a lexicon and rule-based sentiment analysis tool that is *specifically attuned to sentiments expressed in social media*.” [source](https://github.com/cjhutto/vaderSentiment)
- **When to use it, from the project's page** (picked by a model, not rewritten): “VADER (Valence Aware Dictionary and sEntiment Reasoner) is a lexicon and rule-based sentiment analysis tool that is *specifically attuned to sentiments expressed in social media*.” [source](https://github.com/cjhutto/vaderSentiment)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=25812723) · [2](https://github.com/cjhutto/vaderSentiment/issues/70) · [3](https://github.com/cjhutto/vaderSentiment/issues/99)

### Vale

**tool-app** · by Vale (errata-ai / vale-cli) · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2017-02 · active

- **What it does:** Markup-aware prose linter driven by YAML style rules for Markdown, reStructuredText, HTML and code comments, used in docs CI.
- **Good at:** Enforcing house style in documentation pipelines.
- **Weak at:** Rule-based only, so it finds what you encode, not general grammar.
- **What people say:** Most-commented GitHub issues (read this pass): "Improve the release workflow" (29 comments); "Integrate with existing tools" (23 comments); "Help test Vale's new Chrome extension!" (22 comments).
- **Links:** [Repo](https://github.com/vale-cli/vale)
- **Discussion:** [1](https://github.com/vale-cli/vale/issues/150) · [2](https://github.com/vale-cli/vale/issues/10)
- **Popularity:** 6,470 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/vale-cli/vale/issues/778)

### YAKE

**classical-method** · by INESC TEC · needs about 50 MB of memory (estimate) · runs on cpu · licence: AGPL-3.0 (commercial licence also offered) · released 2018-11 · maintained

- **What it does:** Unsupervised single-document keyword extractor using statistical features, with no training data and multilingual support.
- **Good at:** Quick keywords from one document without a corpus or model download.
- **Weak at:** AGPL-3.0 is a trap for closed products.
- **What people say:** Most-commented GitHub issues (read this pass): "Does yake surpport Chinese words ？" (9 comments); "Demo site and API down" (6 comments); "Truncating long documents" (5 comments).
- **Links:** [Repo](https://github.com/INESCTEC/yake)
- **Discussion:** [1](https://github.com/INESCTEC/yake/issues/40) · [2](https://github.com/INESCTEC/yake/issues/75)
- **Popularity:** 1,895 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “YAKE! is a lightweight unsupervised automatic keyword extraction method that uses text statistical features to select the most important keywords from a document.” [source](https://github.com/INESCTEC/yake)

### fastText (library)

**library** · by Meta AI Research · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: MIT · released 2016-07 · superseded

- **What it does:** Tiny C++ tool for word vectors with subword n-grams and very fast linear text classification, with a quantised .ftz model format.
- **Good at:** Training bag-of-n-gram text classifiers in seconds on CPU and shipping them as small files.
- **Weak at:** Repository archived by the owner on 19 March 2024, so no fixes; pip wheels on new Pythons can break.
- **What people say:** Most-commented GitHub issues (read this pass): "Install fails: No module named 'pybind11'" (27 comments); "Advice on using in web server" (26 comments); "Assertion failed on ./fasttext predict" (25 comments).
- **Links:** [Repo](https://github.com/facebookresearch/fastText)
- **Discussion:** [1](https://github.com/facebookresearch/fastText/issues/512) · [2](https://github.com/facebookresearch/fastText/issues/276)
- **Popularity:** 26,494 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/facebookresearch/fastText/issues/73) · [2](https://github.com/facebookresearch/fastText/pull/423)

### FlashText

**library** · by Vikash Singh (vi3k6i5) · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2017-08 · stale

- **What it does:** Python keyword extraction and replacement using a trie, so cost does not grow with the number of keywords.
- **Good at:** Tagging thousands of terms in text faster than regex loops.
- **Weak at:** Not a true Aho-Corasick; Chinese support complaints; last push April 2025.
- **What people say:** Issues include a request to stop using a home-grown algorithm in favour of proper Aho-Corasick and reports that it misbehaves on Chinese text.
- **Links:** [Repo](https://github.com/vi3k6i5/flashtext)
- **Discussion:** [1](https://github.com/vi3k6i5/flashtext/issues/43) · [2](https://github.com/vi3k6i5/flashtext/issues/35) · [3](https://github.com/vi3k6i5/flashtext/issues/44)
- **Popularity:** 5,714 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/vi3k6i5/flashtext/issues/109)

### jieba

**library** · by Sun Junyi (fxsjy) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2012-09 · stale

- **What it does:** Dictionary- and HMM-based Chinese word segmentation with POS tagging and keyword extraction.
- **Good at:** Quick, dependency-light Chinese tokenising.
- **Weak at:** Last release in 2020 and last push in 2024; neural segmenters are more accurate.
- **What people say:** Most-commented GitHub issues (read this pass): "通过用户自定义词典来增强歧义纠错能力" (82 comments); "模型的数据是如何生成的？" (54 comments); "【分享】好多人需要的：关键词带空格和特殊字符方法~~" (24 comments).
- **Links:** [Repo](https://github.com/fxsjy/jieba)
- **Discussion:** [1](https://github.com/fxsjy/jieba/issues/14) · [2](https://github.com/fxsjy/jieba/issues/7)
- **Popularity:** 35,267 GitHub stars · licence on record: MIT
- **When to use it, from the project's page** (picked by a model, not rewritten): “Accurate Mode attempts to cut the sentence into the most accurate segmentations, which is suitable for text analysis.” [source](https://github.com/fxsjy/jieba)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42982323) · [2](https://news.ycombinator.com/item?id=42937651) · [3](https://news.ycombinator.com/item?id=39194412) · [4](https://news.ycombinator.com/item?id=42981929)

### KoNLPy

**library** · by Lucy Park and contributors · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0-or-later · released 2014-05 · stale

- **What it does:** Python wrapper around several Korean morphological analysers (Mecab-ko, Okt, Komoran, Hannanum, Kkma).
- **Good at:** One interface to the common Korean taggers.
- **Weak at:** Java-based wrappers cause JVM install trouble; no commits since 2023; GPL.
- **What people say:** Top issues are Java runtime not found on old Macs, a Java interface not callable and JVM/JDK problems on M1 Macs.
- **Links:** [Repo](https://github.com/konlpy/konlpy)
- **Discussion:** [1](https://github.com/konlpy/konlpy/issues/76) · [2](https://github.com/konlpy/konlpy/issues/81) · [3](https://github.com/konlpy/konlpy/issues/353)
- **Popularity:** 1,490 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “KoNLPy is a Python package for natural language processing of the Korean language.” [source](https://github.com/konlpy/konlpy)
- **Discussions that name it:** [1](https://github.com/konlpy/konlpy/issues/24) · [2](https://github.com/konlpy/konlpy/pull/399)

### SudachiPy

**library** · by Works Applications · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017-09 · stale

- **What it does:** Python port of Sudachi, a Japanese tokenizer with multiple split granularities; the repository is archived and succeeded by a Rust implementation.
- **Good at:** Multi-granularity Japanese tokenisation with a maintained dictionary.
- **Weak at:** Archived; secure environments and dictionary install were complaints.
- **What people say:** Issues: failures in locked-down environments, a wish for an easily installable dictionary and pickling of word info.
- **Links:** [Repo](https://github.com/WorksApplications/SudachiPy)
- **Discussion:** [1](https://github.com/WorksApplications/SudachiPy/issues/148) · [2](https://github.com/WorksApplications/SudachiPy/issues/73) · [3](https://github.com/WorksApplications/SudachiPy/issues/113)
- **Popularity:** 440 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/WorksApplications/SudachiPy/pull/123)

## Where to watch

- github.com/explosion/spaCy discussions
- github.com/Automattic/harper
- r/LanguageTechnology
- r/MachineLearning
- ACL Anthology
- universaldependencies.org
