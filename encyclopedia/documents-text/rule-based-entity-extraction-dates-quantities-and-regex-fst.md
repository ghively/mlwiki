# Rule-based entity extraction: dates, quantities and regex/FST

*Family: [Documents & text](README.md) · 9 entries · maturity: mature · researched 2026-12-02*

Extracts and normalises structured values such as dates, times, amounts, phone numbers and personal data from text using rules, grammars, regexes and finite-state machines.

**Uses:** Turning next Tuesday into a calendar date; Parsing prices, distances and durations from chat; PII detection and redaction; Cleaning scraped data

## State of play

This is the place where non-neural tools still win on predictability and speed. Duckling (Haskell, BSD) is the long-standing composable-rules engine behind many chatbots; dateparser (Python, BSD-3-Clause, 200+ locales) is the practical date parser; Microsoft Recognizers-Text covers numbers, units and dates in about ten languages; HeidelTime does temporal tagging to TIMEX3. Presidio adds regex plus checksum recognisers and optional NER for PII. Several older projects are unmaintained (ctparse archived in 2024). LLMs are now used as fallbacks but are slower and less repeatable.

## What's still missing

No actively maintained, easy-to-install, multilingual successor to Duckling; Python-native equivalents cover only dates or numbers.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [dateparser](#dateparser) | library | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Duckling](#duckling) | library | 0.5 GB | ≤16 GB | cpu | BSD | maintained |
| [HeidelTime](#heideltime) | library | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [Microsoft Recognizers-Text](#microsoft-recognizers-text) | library | 0.2 GB | ≤16 GB | cpu, browser | MIT | maintained |
| [number-parser](#number-parser) | library | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [Presidio recognisers](#presidio-recognisers) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [spaCy Matcher and EntityRuler patterns](#spacy-matcher-and-entityruler-patterns) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [Yauaa (User-Agent Analyzer)](#yauaa-user-agent-analyzer) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [ctparse](#ctparse) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### dateparser

**library** · by Zyte (Scrapinghub) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2014 · active

- **What it does:** Python parser for human dates such as 2 hours ago or French and Russian date strings, with 200+ locales, search_dates for text and timezone handling.
- **Good at:** Messy scraped dates in many languages; relative dates.
- **Weak at:** Language detection is slow on short text; search_dates is described as limited; date order ambiguity needs DATE_ORDER; thousands separators and some non-English relative phrases misparse.
- **What people say:** The issue tracker (111 open) lists misparses such as one-million-days-ago, 2010 Year parsed as 4033 and Portuguese day/month confusion.
- **Links:** [Repo](https://github.com/scrapinghub/dateparser)
- **Discussion:** [1](https://github.com/scrapinghub/dateparser/issues)
- **Popularity:** 2,866 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9807218) · [2](https://news.ycombinator.com/item?id=8654671)

### Duckling

**library** · by Meta (Facebook) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD · released 2016 · maintained

- **What it does:** Haskell engine that parses text into structured values (time, numbers, money, distance, duration, email, phone, URL and more) with composable rules, served over HTTP on port 8000.
- **Good at:** Time and quantity normalisation with locale-aware rules; custom dimensions; used behind chatbot stacks.
- **Weak at:** Haskell toolchain to build; many languages do not cover all dimensions; README shows a legacy Travis badge; 125 open issues.
- **What people say:** A contributor added German compound-numeral parsing, so long spelled-out German numbers become integers. Duckling is compared with HeidelTime and SUTime for date and time tagging, though no benchmark is cited.
- **Links:** [Repo](https://github.com/facebook/duckling)
- **Discussion:** [1](https://github.com/meta/duckling/pull/699)
- **Popularity:** 4,331 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Duckling is a Haskell library that parses text into structured data.” [source](https://github.com/facebook/duckling)

### HeidelTime

**library** · by Heidelberg University · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2010 · maintained

- **What it does:** Rule-based temporal tagger normalising to TIMEX3, with hand-built resources for 13 languages and auto-generated ones for 200+.
- **Good at:** Document-level temporal tagging for news and narratives.
- **Weak at:** Java and UIMA setup; GPL; auto-generated language resources are lower quality.
- **What people say:** HeidelTime is called the best date tagger one developer has used, mainly for its multi-language support. A team switched to it from Timen for that reason, and another pairs it with SUTime for English and HeidelTime for other languages at millions of messages a day. One user hit a NullPointerException when running it from a jar.
- **Links:** [Repo](https://github.com/HeidelTime/heideltime)
- **Discussion:** [1](https://news.ycombinator.com/item?id=11688269) · [2](https://news.ycombinator.com/item?id=11688681) · [3](https://news.ycombinator.com/item?id=14253611) · [4](https://github.com/HeidelTime/heideltime/issues/76)
- **Popularity:** 381 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “HeidelTime is a multilingual, domain-sensitive temporal tagger developed at the Database Systems Research Group at Heidelberg University.” “It extracts temporal expressions from documents and normalizes them according to the TIMEX3 annotation standard.” [source](https://github.com/HeidelTime/heideltime)
- **When to use it, from the project's page** (picked by a model, not rewritten): “HeidelTime can now also be used for English temponym tagging.” [source](https://github.com/HeidelTime/heideltime)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8397074) · [2](https://github.com/HeidelTime/heideltime/issues/35)

### Microsoft Recognizers-Text

**library** · by Microsoft · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2018 · maintained

- **What it does:** Library powering LUIS and the Bot Framework entities: numbers, percentages, units, currency, temperature, booleans, emails, IPs, phone numbers, URLs and date-time, in .NET, JavaScript and alpha Python.
- **Good at:** Multilingual numbers and units; broad English date-time coverage.
- **Weak at:** Language support varies by entity (some are spec-only); Python port is alpha; 175 open issues.
- **What people say:** A developer using Recognizers-Text in a production app praised how comprehensive it is, but said the docs do not explain the terms in its results. It is noted to cover JavaScript, Java, C# and many other languages.
- **Links:** [Repo](https://github.com/microsoft/Recognizers-Text)
- **Discussion:** [1](https://news.ycombinator.com/item?id=34253775) · [2](https://news.ycombinator.com/item?id=34235358)
- **Popularity:** 1,804 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Microsoft.Recognizers.Text provides robust recognition and resolution of entities like numbers, units, and date/time; expressed in multiple languages.” [source](https://github.com/microsoft/Recognizers-Text)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=34239896)

### number-parser

**library** · by Zyte (Scrapinghub) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2020 · maintained

- **What it does:** Converts numbers written as words into digits: cardinals in English, Hindi, Spanish, Ukrainian and Russian; ordinals and fractions in English only.
- **Good at:** Light word-to-number conversion.
- **Weak at:** Few languages; 29 open issues.
- **What people say:** A contributor regenerated the language data from the Unicode CLDR and reported errors in the source data for Lithuanian, which the project then had to work around.
- **Links:** [Repo](https://github.com/scrapinghub/number-parser)
- **Discussion:** [1](https://github.com/scrapinghub/number-parser/pull/19)
- **Popularity:** 133 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “Identifying the numbers in a text string, converting them to corresponding numeric values while ignoring non-numeric words.” [source](https://github.com/scrapinghub/number-parser)
- **Discussions that name it:** [1](https://github.com/scrapinghub/number-parser/issues/18) · [2](https://github.com/scrapinghub/number-parser/pull/24) · [3](https://github.com/scrapinghub/number-parser/pull/60) · [4](https://github.com/scrapinghub/number-parser/pull/64)

### Presidio recognisers

**library** · by Microsoft (now data-privacy-stack) · n/a (optional spaCy or transformer NER) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · active

- **What it does:** PII detection and anonymisation framework whose pattern recognisers combine regex, checksums and context words and can plug in NER models.
- **Good at:** Redacting emails, phone numbers, card and ID numbers with extensible recognisers.
- **Weak at:** The README warns detection cannot guarantee finding all sensitive data; project has moved homes, so check the transition notice.
- **What people say:** One developer put Presidio and spaCy behind a proxy that masks health identifiers before text reaches hosted LLM APIs. Another notes that its regex recognisers are predefined patterns that sit alongside an NLP engine.
- **Links:** [Repo](https://github.com/microsoft/presidio)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47170778) · [2](https://news.ycombinator.com/item?id=20813331)
- **Popularity:** 12,168 GitHub stars · licence on record: MIT

### spaCy Matcher and EntityRuler patterns

**library** · by Explosion · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017 · active

- **What it does:** Token-pattern and phrase matching engines for building custom rule-based entity extractors inside spaCy pipelines.
- **Good at:** Mixing rules with part-of-speech and dictionary lookups; combining with statistical NER.
- **Weak at:** Not a normaliser: you write the value conversion yourself.
- **Research note (no link, unverified):** Common complement to Duckling or dateparser in spaCy stacks.
- **Links:** [Home](https://spacy.io/usage/rule-based-matching)

### Yauaa (User-Agent Analyzer)

**library** · by Niels Basjes · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2013 · active

- **What it does:** Rule-based Java parser extracting device, browser and OS attributes from User-Agent strings and Client Hints, with UDFs for Flink, Hive, Trino and others.
- **Good at:** Deterministic extraction at big-data scale.
- **Weak at:** Java ecosystem; narrow to user-agent strings.
- **What people say:** A developer trying to use Yauaa in an Android app got an InvalidParserConfigurationException saying no config files could be found.
- **Links:** [Repo](https://github.com/nielsbasjes/yauaa)
- **Discussion:** [1](https://github.com/nielsbasjes/yauaa/issues/141)
- **Popularity:** 958 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/nielsbasjes/yauaa/issues/2120) · [2](https://github.com/nielsbasjes/yauaa/issues/216) · [3](https://github.com/nielsbasjes/yauaa/issues/173)

### ctparse

**library** · by Comtravo · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019 · stale

- **What it does:** Pure-Python time-expression parser for English and German that combines regex production rules with a learned ranking, inspired by Duckling.
- **Good at:** Mixed German-English time phrases.
- **Weak at:** Archived February 2024; interprets expressions but does not locate them in text.
- **Research note (no link, unverified):** Archived and read-only.
- **Links:** [Repo](https://github.com/comtravo/ctparse)
- **Popularity:** 130 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33709146) · [2](https://github.com/comtravo/ctparse/pull/28)

## Where to watch

- github.com/facebook/duckling
- github.com/scrapinghub
- github.com/microsoft/presidio
- r/LanguageTechnology
- r/datascience
