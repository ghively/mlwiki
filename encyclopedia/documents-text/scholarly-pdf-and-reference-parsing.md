# Scholarly PDF and reference parsing

*Family: [Documents & text](README.md) · 11 entries · maturity: mature · researched 2026-12-02*

Turns academic PDFs into structured data: title, authors, sections and, above all, individual parsed references with their fields.

**Uses:** Building citation graphs from PDFs; Importing a reading library with clean metadata; Training-data preparation from papers; Checking reference lists against Crossref

## State of play

GROBID is the de facto open tool: a Java service with CRF models by default and optional deep-learning (DeLFT) models for better reference parsing, used in production by large scholarly services. CERMINE, Science Parse and ParsCit are older and mostly stale. AnyStyle (Ruby, CRF) is popular for parsing raw reference strings. Neural PDF-to-markup models (Nougat, Docling, Marker, dots) read papers but do not replace field-level reference parsers. A newcomer, citeparse, tries small local LLMs for reference strings. Open problems include non-English references, books and web sources, and consolidating matches with DOIs.

## What's still missing

No open, small neural reference parser clearly beats GROBID's DeLFT models across languages and styles; Japanese, humanities and book-style citations are thin.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AnyStyle](#anystyle) | library | 0.5 GB | ≤16 GB | cpu | BSD-style (GitHub could not detect; check repo) | maintained |
| [biblio-glutton](#biblio-glutton) | library | 8 GB | ≤16 GB | cpu | not stated by GitHub | active |
| [citeparse](#citeparse) | neural-model | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [DeLFT](#delft) | library | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [GROBID](#grobid) | library | 4 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [refextract (INSPIRE)](#refextract-inspire) | library | 0.3 GB | ≤16 GB | cpu | GPL-2.0 | maintained |
| [CERMINE](#cermine) | library | 2 GB | ≤16 GB | cpu | AGPL-3.0 | stale |
| [Nougat](#nougat) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | code MIT; weights CC-BY-NC (non-commercial) | stale |
| [ParsCit](#parscit) | library | 0.5 GB | ≤16 GB | cpu | LGPL-3.0 | stale |
| [Science Parse](#science-parse) | library | 4 GB | ≤16 GB | cpu | Apache-2.0 | superseded |
| [scipdf_parser](#scipdf_parser) | library | 4 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### AnyStyle

**library** · by Sylvester Keil (inukshuk) · CRF models params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-style (GitHub could not detect; check repo) · released 2011-08 · maintained

- **What it does:** Ruby gem and web tool that parses raw bibliographic reference strings into fields using CRF models you can retrain with your own examples.
- **Good at:** Quick parsing of plain-text reference lists, including humanities styles with footnotes; trainable.
- **Weak at:** Works on text, not PDFs; no commits since 2025-05.
- **What people say:** Reported to work well on endnote-style citations but to miss footnote citations, and one user asked whether anyone was training it on footnote examples.
- **Links:** [Repo](https://github.com/inukshuk/anystyle)
- **Discussion:** [1](https://github.com/inukshuk/anystyle/issues/129)
- **Popularity:** 1,304 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “AnyStyle is a fast and smart parser of bibliographic references.” [source](https://github.com/inukshuk/anystyle)
- **Discussions that name it:** [1](https://github.com/inukshuk/anystyle/issues/195) · [2](https://github.com/inukshuk/anystyle/issues/109) · [3](https://github.com/inukshuk/anystyle/issues/171) · [4](https://github.com/inukshuk/anystyle/issues/191)

### biblio-glutton

**library** · by kermitt2 · needs about 8 GB of memory (estimate) · runs on cpu · licence: not stated by GitHub · released 2017-08 · active

- **What it does:** Bibliographic lookup service that matches parsed references to DOIs and metadata; GROBID uses it to consolidate extracted citations.
- **Good at:** Fast local matching against a Crossref/other data dump.
- **Weak at:** Needs to ingest and index large bibliographic dumps, so disk use is much larger than the parser itself.
- **What people say:** Users building its local database have hit import errors, including an unrecognised field when loading a newer Unpaywall dump and a crash from a missing _id field in the latest Crossref dump. One user found a PDF page whose references failed lookup here but resolved through Crossref.
- **Links:** [Repo](https://github.com/kermitt2/biblio-glutton)
- **Discussion:** [1](https://github.com/kermitt2/biblio-glutton/issues/37) · [2](https://github.com/kermitt2/biblio-glutton/pull/50) · [3](https://github.com/kermitt2/biblio-glutton/issues/121)
- **Popularity:** 153 GitHub stars

### citeparse

**neural-model** · by community (un-seen) · small local model (not stated) params · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Converts reference strings to CSL-JSON or BibTeX with a small local model and includes a checker for fake or hallucinated references.
- **Good at:** Explicitly aimed at checking for invented citations as well as parsing.
- **Weak at:** One-star, month-old repo; unproven.
- **Research note (no link, unverified):** No community discussion yet.
- **Links:** [Repo](https://github.com/un-seen/citeparse)
- **Popularity:** 1 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50569474)

### DeLFT

**library** · by kermitt2 · RNN / transformer sequence labellers params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2018-04 · active

- **What it does:** Deep-learning framework for text sequence labelling that GROBID can use for its better reference and header models.
- **Good at:** Higher-accuracy citation parsing than the CRF defaults according to the GROBID README.
- **Weak at:** Heavier install and runtime than CRF; GPU recommended.
- **What people say:** Pull requests on the project have mainly added feature-channel and layout feature handling for its sequence labelling models.
- **Links:** [Repo](https://github.com/kermitt2/delft)
- **Discussion:** [1](https://github.com/kermitt2/delft/pull/82)
- **Popularity:** 418 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/kermitt2/delft/pull/123)

### GROBID

**library** · by Patrice Lopez / kermitt2 community (grobidOrg) · CRF models; optional deep-learning models params · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2008 · active

- **What it does:** Machine-learning service that extracts header metadata, full text, citations and parsed references from scholarly PDFs into TEI XML, with PDF coordinates, name and date parsing, and funder and licence detection. Defaults to CRF models; DeLFT models add accuracy for references.
- **Good at:** Reference extraction and parsing at scale; used by large scholarly services; runs on ordinary CPUs; clients in Python, Java and Node.
- **Weak at:** Windows is no longer officially supported; the official Docker image has not worked on Apple Silicon; deep-learning mode needs Python/JEP and ideally a GPU; layout-heavy or scanned PDFs need OCR first.
- **What people say:** A maintainer thread says the grobid/grobid image fails on M1/M2 Macs while a separate arm build works, and that the team is short on time for packaging fixes. The README itself calls it production ready.
- **Links:** [Repo](https://github.com/kermitt2/grobid) · [Home](https://github.com/kermitt2/grobid)
- **Discussion:** [1](https://github.com/grobidOrg/grobid/issues/1089)
- **Popularity:** 5,255 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8130467) · [2](https://news.ycombinator.com/item?id=50569474) · [3](https://news.ycombinator.com/item?id=43862440) · [4](https://github.com/grobidOrg/grobid/issues/577)

### refextract (INSPIRE)

**library** · by INSPIRE-HEP / CERN · rule-based params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2016-01 · maintained

- **What it does:** Extracts and normalises bibliographic references from (mainly high-energy-physics) articles using rules and journal-title knowledge bases.
- **Good at:** Physics citations with journal abbreviations.
- **Weak at:** Tuned to HEP conventions; GPL.
- **What people say:** Users report install and import trouble, including an import failure under both Python 2 and Python 3 after a pip install. Recent contributions refactor knowledge-base file handling and add texkey extraction from PDFs.
- **Links:** [Repo](https://github.com/inspirehep/refextract)
- **Discussion:** [1](https://github.com/inspirehep/refextract/issues/57) · [2](https://github.com/inspirehep/refextract/pull/27) · [3](https://github.com/inspirehep/refextract/pull/18)
- **Popularity:** 143 GitHub stars · licence on record: GPL-2.0

### CERMINE

**library** · by CeON (University of Warsaw) · SVM / CRF classifiers params · needs about 2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2013 · stale

- **What it does:** Java system that extracts metadata, full text and parsed references from scientific PDFs.
- **Good at:** Self-contained Java tool with a simple web service.
- **Weak at:** No commits since 2022; AGPL; accuracy generally behind current GROBID.
- **Research note (no link, unverified):** Appears in older comparison papers; most new projects pick GROBID.
- **Links:** [Repo](https://github.com/CeON/CERMINE)
- **Popularity:** 516 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CERMINE: automatic extraction of structured metadata from scientific literature.” [source](https://github.com/CeON/CERMINE)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43058561) · [2](https://github.com/CeON/CERMINE/issues/7)

### Nougat

**neural-model** · by Meta AI · about 0.35B (base) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: code MIT; weights CC-BY-NC (non-commercial) · released 2023-06 · stale

- **What it does:** Vision-transformer model that converts academic page images to Markdown with LaTeX, without a separate OCR step.
- **Good at:** Equations and tables in arXiv-style papers.
- **Weak at:** Repeats and hallucinates on pages unlike its training set; not a field-level reference parser; weights are non-commercial; no commits since 2025-02.
- **Research note (no link, unverified):** Was the first neural paper-to-Markdown tool; most users have since moved to Marker, Docling or newer VLM parsers.
- **Links:** [Repo](https://github.com/facebookresearch/nougat)
- **Popularity:** 10,103 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This is the official repository for Nougat, the academic document PDF parser that understands LaTeX math and tables.” [source](https://github.com/facebookresearch/nougat)
- **Discussions that name it:** [1](https://github.com/facebookresearch/nougat/issues/96) · [2](https://github.com/facebookresearch/nougat/issues/174) · [3](https://github.com/facebookresearch/nougat/issues/11)

### ParsCit

**library** · by National University of Singapore (knmnyn) · CRF params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2010-07 · stale

- **What it does:** CRF-based reference-string parser and citation-context locator in Perl.
- **Good at:** Lightweight and simple for plain-text reference strings.
- **Weak at:** Dormant since about 2020; accuracy behind newer neural parsers.
- **Research note (no link, unverified):** Mentioned in older comparisons only.
- **Links:** [Repo](https://github.com/knmnyn/ParsCit)
- **Popularity:** 161 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/knmnyn/ParsCit/issues/31) · [2](https://github.com/knmnyn/ParsCit/issues/6) · [3](https://github.com/knmnyn/ParsCit/issues/15) · [4](https://github.com/knmnyn/ParsCit/issues/13)

### Science Parse

**library** · by Allen Institute for AI · CRF + heuristics params · needs about 4 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2015-08 · superseded

- **What it does:** Parses scientific PDFs into title, authors, sections and references; the AI2 team later moved on to other tooling.
- **Good at:** Historical dataset building (Semantic Scholar corpus).
- **Weak at:** Last pushed in 2024 and widely regarded as superseded by GROBID.
- **Research note (no link, unverified):** No current practitioner threads; cited mostly in older work.
- **Links:** [Repo](https://github.com/allenai/science-parse)
- **Popularity:** 712 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Science Parse parses scientific papers (in PDF form) and returns them in structured form.” [source](https://github.com/allenai/science-parse)
- **Discussions that name it:** [1](https://github.com/allenai/science-parse/pull/33) · [2](https://github.com/allenai/science-parse/pull/25) · [3](https://github.com/allenai/science-parse/pull/41)

### scipdf_parser

**library** · by Titipat Achakulvisut · n/a (wraps GROBID) params · needs about 4 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-07 · stale

- **What it does:** Python wrapper that calls a GROBID server and returns parsed content and figures as Python dictionaries.
- **Good at:** Quick access to GROBID output from Python.
- **Weak at:** Needs a GROBID server running; not updated since 2024-03.
- **Research note (no link, unverified):** A convenience wrapper; the official GROBID Python client is the usual alternative.
- **Links:** [Repo](https://github.com/titipata/scipdf_parser)
- **Popularity:** 458 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A Python parser for scientific PDF based on GROBID.” [source](https://github.com/titipata/scipdf_parser)
- **Discussions that name it:** [1](https://github.com/titipata/scipdf_parser/issues/5) · [2](https://github.com/titipata/scipdf_parser/issues/24) · [3](https://github.com/titipata/scipdf_parser/issues/3) · [4](https://github.com/titipata/scipdf_parser/issues/16)

## Where to watch

- kermitt2 / grobidOrg on GitHub
- OpenAlex and Crossref developer lists
- Zotero forums (reference parsing)
- Hugging Face: scholarly PDF models
