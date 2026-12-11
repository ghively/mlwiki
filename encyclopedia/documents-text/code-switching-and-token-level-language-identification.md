# Code-switching and token-level language identification

*Family: [Documents & text](README.md) · 6 entries · maturity: early · researched 2026-12-02*

Identifies the language of each word or span in mixed-language text rather than assigning one label to the whole document.

**Uses:** Routing mixed Hinglish, Spanglish or Arabizi text to the right tokenizer or model; Cleaning multilingual web crawls; Social-media analysis of bilingual speakers; Pre-processing for translation of mixed input

## State of play

Document-level language ID is mature (fastText, GlotLID, Lingua, langid.py). Token-level and code-switch detection is far thinner. MaskLID (ACL 2024) is the practical training-free route: it repeatedly masks the features that drove the first label so a second language can surface, on top of GlotLID. Lingua-py has an experimental mixed-language mode that returns language spans, and Polyglot offers older word-level tooling. Most supervised token-level taggers are research checkpoints for specific pairs (for example Spanish-English or Hindi-English) rather than maintained packages.

## What's still missing

No maintained open token-level code-switch tagger package for common pairs (Hinglish, Spanglish, Arabizi) was verified.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [fastText lid.176](#fasttext-lid176) | neural-model | 0.1 GB | ≤16 GB | cpu, phone | CC-BY-SA-3.0 | maintained |
| [GlotLID](#glotlid) | neural-model | 0.2 GB | ≤16 GB | cpu | Apache-2.0 (with data notices) | active |
| [Lingua (lingua-py)](#lingua-lingua-py) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [MaskLID](#masklid) | classical-method | 1 GB | ≤16 GB | cpu | MIT | active |
| [langid.py](#langidpy) | classical-method | 0.1 GB | ≤16 GB | cpu | see repository LICENSE | stale |
| [Polyglot](#polyglot) | library | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | stale |

## Entries

### fastText lid.176

**neural-model** · by Meta AI · fastText; compressed model about 1 MB params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: CC-BY-SA-3.0 · released 2017 · maintained

- **What it does:** Pretrained fastText language identifier for 176 languages, available in a full and a compressed form.
- **Good at:** Extremely small and fast; the default document-level ID in many data pipelines.
- **Weak at:** No span or token-level output; limited to 176 languages.
- **Research note (no link, unverified):** GlotLID positions itself as the wider-coverage successor.
- **Links:** [Home](https://fasttext.cc/docs/en/language-identification.html)

### GlotLID

**neural-model** · by CIS LMU Munich · fastText; v4 783 MB full, 101 MB quantised, small 35 MB quantised params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (with data notices) · released 2023 · active

- **What it does:** fastText language identifier covering about 2,000 labels (ISO 639-3 plus script); v4 adds word-level n-grams that make per-word scores exact, which MaskLID uses for code-switching.
- **Good at:** Very wide language coverage including low-resource languages; fast on CPU.
- **Weak at:** Document-level by default; confusion between closely related languages remains.
- **What people say:** Native speakers report that GlotLID v3 labels almost all Tigre training data as Tigrinya, and that v4 regressed on Swiss German. Romansh recall in the small v4 model is low, and users ask for two-letter language codes for translation pipelines.
- **Links:** [Repo](https://github.com/cisnlp/GlotLID)
- **Discussion:** [1](https://github.com/cisnlp/GlotLID/issues/10) · [2](https://github.com/cisnlp/GlotLID/issues/13) · [3](https://github.com/cisnlp/GlotLID/issues/12) · [4](https://github.com/cisnlp/GlotLID/issues/1)
- **Popularity:** 229 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “This software includes a machine learning model for language identification based on statistical representations (e.g., character n-grams and linear classification).” [source](https://github.com/cisnlp/GlotLID)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Due to its design, this model performs classification only and is not capable of generating or reconstructing source texts.” [source](https://github.com/cisnlp/GlotLID)

### Lingua (lingua-py)

**library** · by Peter M. Stahl · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2022 · active

- **What it does:** Offline language detector for 75 languages built for short text, with a detect_multiple_languages_of method that splits text into contiguous single-language spans. Version 2.x is a Rust core with Python bindings.
- **Good at:** Short strings and single words; a few dozen MB of memory even with all languages loaded; span output for mixed text.
- **Weak at:** The mixed-language mode is labelled experimental and works best with several long words per language.
- **What people say:** One user checking dependencies for Python 3.13 found that lingua-py had no build for that version and asked for support.
- **Links:** [Repo](https://github.com/pemistahl/lingua-py)
- **Discussion:** [1](https://github.com/pemistahl/lingua-py/issues/239)
- **Popularity:** 1,824 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/pemistahl/lingua-py/issues/155) · [2](https://github.com/pemistahl/lingua-py/issues/209)

### MaskLID

**classical-method** · by CIS LMU Munich · n/a (uses GlotLID fastText model) params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024 · active

- **What it does:** Training-free code-switching detector that iteratively masks features tied to the dominant language and reclassifies with an existing sentence-level LID, so a second language can be found. Optional GlotScript support helps with mixed-script text.
- **Good at:** Adding code-switch detection to a fastText LID without any training; thousands of language labels via GlotLID.
- **Weak at:** Gives language sets and rough spans rather than a gold-standard word tagger; presets need tuning; tiny repository.
- **Research note (no link, unverified):** Small community footprint (about a dozen stars); the README itself says plain sentence-level LID often returns only the dominant language, which is the gap it targets.
- **Links:** [Repo](https://github.com/cisnlp/MaskLID)
- **Popularity:** 13 GitHub stars · licence on record: MIT

### langid.py

**classical-method** · by Marco Lui · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: see repository LICENSE · released 2011 · stale

- **What it does:** Single-file Naive Bayes language identifier trained on 97 languages, usable as a library, CLI or web service.
- **Good at:** Drop-in, domain-robust document-level ID; trainable on your own data.
- **Weak at:** No code-switching support; restricting the language set can force wrong answers; Python 2-era training tools.
- **Research note (no link, unverified):** Widely used as a baseline; the README warns that limiting languages gave an English sentence an Italian label in its own example.
- **Links:** [Repo](https://github.com/saffsd/langid.py)
- **Popularity:** 2,463 GitHub stars
- **Discussions that name it:** [1](https://github.com/saffsd/langid.py/issues/27) · [2](https://github.com/saffsd/langid.py/issues/28) · [3](https://github.com/saffsd/langid.py/issues/24) · [4](https://github.com/saffsd/langid.py/issues/40) · [5](https://news.ycombinator.com/item?id=6761110)

### Polyglot

**library** · by community (Rami Al-Rfou) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2015 · stale

- **What it does:** Multilingual NLP pipeline covering language detection (196 languages), tokenisation, NER, morphology, sentiment and transliteration.
- **Good at:** Broad one-package multilingual coverage for older pipelines.
- **Weak at:** Dated build setup, 159 open issues, GPL licence, and detection is document-level.
- **What people say:** pySBD's issue tracker has a thread comparing it with Polyglot, which shows people treat it as a legacy multilingual baseline.
- **Links:** [Repo](https://github.com/aboSamoor/polyglot)
- **Discussion:** [1](https://github.com/nipunsadvilkar/pySBD/issues)
- **Popularity:** 2,362 GitHub stars
- **Discussions that name it:** [1](https://github.com/aboSamoor/polyglot/issues/10) · [2](https://github.com/aboSamoor/polyglot/issues/12) · [3](https://github.com/aboSamoor/polyglot/issues/80) · [4](https://github.com/aboSamoor/polyglot/issues/71) · [5](https://github.com/aboSamoor/polyglot/issues/26)

## Where to watch

- github.com/cisnlp
- r/LanguageTechnology
- ACL SIGTYP and CALCS workshop papers
- LinCE benchmark releases
