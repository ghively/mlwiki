# Transliteration, romanisation and diacritic restoration

*Family: [Documents & text](README.md) · 15 entries · maturity: mature · researched 2026-12-02*

Converts text between scripts or into Latin letters, and re-inserts accents, tone marks or vowel signs that were stripped from text.

**Uses:** Indexing and searching names across scripts; Typing in Latin letters to get native script (input methods); Restoring accents in OCR or lazily typed text; Making URLs and file names from non-Latin titles

## State of play

Rule tables dominate: Unidecode and ICU for generic ASCII or Latin output, uroman for any script, Aksharamukha and indic-transliteration for Indic scripts, pykakasi and cutlet for Japanese, pypinyin for Chinese and Epitran for IPA. Neural transliteration appears where rules are ambiguous: AI4Bharat's IndicXlit (about 11M parameters, 21 languages) and recent 0.8B to 9B LLM fine-tunes that act as input-method engines. Diacritic restoration is done per language with small seq2seq or token-classification models (Vietnamese ViT5, Romanian mT5, Hebrew DictaBERT menaked, Levantine Arabic, Yoruba). Round-trip and information loss (kanji readings, unvocalised Arabic and Hebrew) remain the core problem.

## What's still missing

No single multilingual neural diacritic restorer; Arabic diacritisation tools I looked for (CAMeL Tools page does not list it) were not verified, and Vietnamese, Romanian and Yoruba models are one-off uploads.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Aksharamukha](#aksharamukha) | library | 0.1 GB | ≤16 GB | cpu | GPL-3.0 (licence file in repo) | maintained |
| [cutlet](#cutlet) | library | 0.2 GB | ≤16 GB | cpu | MIT | maintained |
| [DictaBERT large-char menaked](#dictabert-large-char-menaked) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | CC-BY-4.0 | active |
| [Epitran](#epitran) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [ICU transliterator](#icu-transliterator) | library | 0.1 GB | ≤16 GB | cpu, phone, browser | Unicode licence (see repository) | active |
| [indic_transliteration](#indic_transliteration) | library | 50 MB | ≤16 GB | cpu | MIT | maintained |
| [IndicXlit](#indicxlit) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Levanti diacritics-to-transliteration and Yoruba diacritics models](#levanti-diacritics-to-transliteration-and-yoruba-diacritics-models) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | CC-BY-SA-4.0 (Levanti); CC-BY-NC-4.0 (Yoruba) | maintained |
| [pykakasi](#pykakasi) | library | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [pypinyin](#pypinyin) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Transliteration 2.0 (UnimeType)](#transliteration-20-unimetype) | neural-model | 3.5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | active |
| [Unidecode](#unidecode) | library | 50 MB | ≤16 GB | cpu | GPL-2.0-or-later | maintained |
| [uroman](#uroman) | classical-method | 0.1 GB | ≤16 GB | cpu | see repository LICENSE (not stated on page) | maintained |
| [vn-diacritic-vit5-base](#vn-diacritic-vit5-base) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (treat output as CC-BY-SA-4.0 per card) | active |
| [mt5-base-romanian-diacritics](#mt5-base-romanian-diacritics) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |

## Entries

### Aksharamukha

**library** · by Vinodh Rajan · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 (licence file in repo) · released 2018 · maintained

- **What it does:** Script converter for 120 Indic and related scripts with 21 romanisation methods, lossless among the main Indian scripts.
- **Good at:** Historic and minority Brahmic scripts.
- **Weak at:** GPL; fewer than 100 stars.
- **What people say:** One user calls it really helpful for research and says it works very well inside a general transliteration tool. Reported issues include slow repeated calls, with an LRU cache suggested, Python 3.12 syntax warnings on import, and Tibetan IAST output that differs from the ALA-LC romanisation tables.
- **Links:** [Repo](https://github.com/virtualvinodh/aksharamukha-python)
- **Discussion:** [1](https://github.com/virtualvinodh/aksharamukha-python/issues/3) · [2](https://github.com/virtualvinodh/aksharamukha-python/issues/27) · [3](https://github.com/virtualvinodh/aksharamukha-python/issues/12) · [4](https://github.com/virtualvinodh/aksharamukha-python/issues/11)
- **Popularity:** 65 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Aksharamukha aims to provide transliteration a.k.a script conversion between various scripts within the Indic cultural sphere.” “Apart from the simple mapping of characters, Askharamukha also attempts to implement various script/language-specific orthographic conventions (where known) such as vowel lengths, gemination and nasalization.” [source](https://github.com/virtualvinodh/aksharamukha-python)

### cutlet

**library** · by Paul McCann (polm) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020 · maintained

- **What it does:** Japanese-to-romaji converter on fugashi and UniDic with Modified Hepburn, Kunrei and Nihon-shiki and a slug mode.
- **Good at:** Natural-looking romaji with proper-noun capitalisation.
- **Weak at:** No macrons, traditional or passport Hepburn.
- **What people say:** A GitHub issue reports intermittent KeyErrors when cutlet is used inside a threaded Python bot.
- **Links:** [Repo](https://github.com/polm/cutlet)
- **Discussion:** [1](https://github.com/polm/cutlet/issues/59)
- **Popularity:** 387 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Cutlet is a tool to convert Japanese to romaji.” [source](https://github.com/polm/cutlet)
- **Discussions that name it:** [1](https://github.com/polm/cutlet/issues/21) · [2](https://github.com/polm/cutlet/issues/53) · [3](https://github.com/polm/cutlet/issues/68) · [4](https://github.com/polm/cutlet/issues/15)

### DictaBERT large-char menaked

**neural-model** · by DICTA · large character-level params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-4.0 · released 2024 · active

- **What it does:** Character-level Hebrew model that adds nikud (vowel marks) to unvocalised text.
- **Good at:** Hebrew vocalisation.
- **Weak at:** Hebrew only; I did not read the card in detail.
- **Research note (no link, unverified):** Over 3,000 downloads and 11 likes.
- **Links:** [Hugging Face](https://huggingface.co/dicta-il/dictabert-large-char-menaked)
- **Popularity:** 11 Hugging Face likes · 3,211 recent downloads · licence on record: cc-by-4.0

### Epitran

**library** · by David Mortensen · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018 · active

- **What it does:** Rule-based grapheme-to-phoneme tool producing IPA for over 100 language-script pairs, with a backoff mode for mixed scripts.
- **Good at:** Phonetic transcription for low-resource languages.
- **Weak at:** Opaque orthographies (Arabic, French, Irish, Portuguese) have limited accuracy; English needs Flite.
- **What people say:** A GitHub issue reports a KeyError when transcribing English text such as 'spark', traced to the flite English grapheme-to-phoneme path.
- **Links:** [Repo](https://github.com/dmort27/epitran)
- **Discussion:** [1](https://github.com/dmort27/epitran/issues/38)
- **Popularity:** 843 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A library and tool for transliterating orthographic text as IPA (International Phonetic Alphabet).” “Convert text (in Unicode-encoded orthography of the language specified in the constructor) to IPA, which is returned. normpunc enables punctuation normalization and ligatures enables non-standard IPA ligatures like "ʤ" and "ʨ".” [source](https://github.com/dmort27/epitran)
- **Discussions that name it:** [1](https://github.com/dmort27/epitran/issues/35) · [2](https://github.com/dmort27/epitran/issues/135) · [3](https://github.com/dmort27/epitran/pull/200)

### ICU transliterator

**library** · by Unicode Consortium · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: Unicode licence (see repository) · released 1999 · active

- **What it does:** The ICU library includes rule-based transliterators (for example Any-Latin and Latin-ASCII) available from C, Java and Python bindings.
- **Good at:** Wide script coverage with rule composition.
- **Weak at:** I did not verify transliterator coverage details in this pass.
- **What people say:** Practitioners call the ICU transliterator fairly sophisticated and configurable, and praise PHP's intl bindings for exposing it and BreakIterator. Rules such as Any-Latin; Latin-ASCII map letters to sound-alike ASCII rather than only stripping diacritics. One note says the ICU engine caps rewrites per input code point at 16.
- **Links:** [Repo](https://github.com/unicode-org/icu)
- **Discussion:** [1](https://news.ycombinator.com/item?id=2266111) · [2](https://news.ycombinator.com/item?id=8665180) · [3](https://news.ycombinator.com/item?id=37443880) · [4](https://news.ycombinator.com/item?id=48843566)
- **Popularity:** 3,656 GitHub stars

### indic_transliteration

**library** · by community (sanskrit-coders) · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2016 · maintained

- **What it does:** Python package (sanscript) for converting between Indic scripts and schemes such as IAST, ITRANS, Harvard-Kyoto and Velthuis.
- **Good at:** Sanskrit scholarship workflows.
- **Weak at:** Some legacy code marked unmaintained in the repo.
- **What people say:** Users report wrong output for some inputs, such as 'indian' converted to 'imdiyana' with n and m not distinguished. Others ask for extended schemes that handle the short e and o of South Indian languages such as Tamil.
- **Links:** [Repo](https://github.com/indic-transliteration/indic_transliteration)
- **Discussion:** [1](https://github.com/indic-transliteration/indic_transliteration_py/issues/17) · [2](https://github.com/indic-transliteration/indic_transliteration_py/issues/5)
- **Popularity:** 216 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/indic-transliteration/indic_transliteration_py/issues/9) · [2](https://github.com/indic-transliteration/indic_transliteration_py/issues/33) · [3](https://github.com/indic-transliteration/indic_transliteration_py/issues/4)

### IndicXlit

**neural-model** · by AI4Bharat · about 11M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · maintained

- **What it does:** Transformer for Roman-to-native and native-to-Roman transliteration across 21 Indic languages, trained on the Aksharantar word-pair corpus.
- **Good at:** Typing Indic languages in Latin script; tiny.
- **Weak at:** Word-level; 23 open issues; slower repo updates.
- **What people say:** Users find the released IndicXlit model hard to load because no state dictionary ships with it, and report that fairseq fails to install on some systems, including Windows. Others say transliteration is very slow without a GPU and that Indic-English fine-tuning hit a size mismatch. A pull request added offline model loading and newer Python support and cut idle RAM use.
- **Links:** [Repo](https://github.com/AI4Bharat/IndicXlit)
- **Discussion:** [1](https://github.com/AI4Bharat/IndicXlit/issues/8) · [2](https://github.com/AI4Bharat/IndicXlit/issues/31) · [3](https://github.com/AI4Bharat/IndicXlit/issues/20) · [4](https://github.com/AI4Bharat/IndicXlit/issues/18) · [5](https://github.com/AI4Bharat/IndicXlit/pull/48)
- **Popularity:** 148 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/AI4Bharat/IndicXlit/issues/21)

### Levanti diacritics-to-transliteration and Yoruba diacritics models

**neural-model** · by community (guymorlan; kenny0bi) · BERT-class token classifiers params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: CC-BY-SA-4.0 (Levanti); CC-BY-NC-4.0 (Yoruba) · released 2024 · maintained

- **What it does:** Token-classification models that add diacritics to Levantine Arabic transliteration and to Yoruba text.
- **Good at:** Low-resource languages with few alternatives.
- **Weak at:** Small training sets; Yoruba model is non-commercial.
- **Research note (no link, unverified):** Tens of downloads; early.
- **Links:** [Hugging Face](https://huggingface.co/guymorlan/levanti_diacritics2translit)
- **Popularity:** 259 recent downloads · licence on record: cc-by-sa-4.0

### pykakasi

**library** · by Hiroshi Miura · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2011 · active

- **What it does:** Converts hiragana, katakana and kanji to romaji and kana with Hepburn output and furigana-style segments.
- **Good at:** No MeCab needed; lightweight.
- **Weak at:** GPL; dictionary-based readings.
- **What people say:** Practitioners say pykakasi is prone to errors, with one citing 大いばり rendered as ooibari rather than daiibari. Reported bugs include exceptions on the characters 々 and 〇, and a reading of 色 in オレンジ色 that the reporter expects to be いろ rather than しょく. Others ask for structured output instead of delimited strings.
- **Links:** [Repo](https://github.com/miurahr/pykakasi)
- **Discussion:** [1](https://news.ycombinator.com/item?id=36675917) · [2](https://github.com/miurahr/pykakasi/issues/46) · [3](https://github.com/miurahr/pykakasi/issues/120) · [4](https://github.com/miurahr/pykakasi/issues/21)
- **Popularity:** 467 GitHub stars · licence on record: GPL-3.0

### pypinyin

**library** · by Huang Huang (mozillazg) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014 · active

- **What it does:** Chinese characters to pinyin with phrase-based reading choice, polyphone handling and many styles (tone marks, numbers, Bopomofo, Wade-Giles).
- **Good at:** Sorting, search and annotation of Chinese text.
- **Weak at:** Context-free beyond phrase dictionaries; basic Traditional support.
- **What people say:** One Hacker News user says their team uses pypinyin with no complaints, and another pairs it with spaCy for segmentation. Reported issues include slow dictionary loading under VS Code's debugpy on Windows, and a corpus check that found frequent disagreement on the character 一 and on tone sandhi, though its reference labels are noted as questionable.
- **Links:** [Repo](https://github.com/mozillazg/python-pinyin)
- **Discussion:** [1](https://news.ycombinator.com/item?id=33932359) · [2](https://news.ycombinator.com/item?id=48674732) · [3](https://github.com/mozillazg/python-pinyin/issues/319) · [4](https://github.com/mozillazg/python-pinyin/issues/133)
- **Popularity:** 5,401 GitHub stars · licence on record: MIT

### Transliteration 2.0 (UnimeType)

**neural-model** · by UnimeType (community) · 0.8B, 4B and 9B (Qwen3.5 base) params · needs about 3.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2026 · active

- **What it does:** On-device input-method LLM fine-tunes converting romanised or ASCII-typed text (pinyin, romaji, Hinglish, Arabizi and more) into native script while leaving English words, URLs and code untouched; GGUF and MLX builds exist.
- **Good at:** Mixed text where English terms must stay unchanged; small quantised builds (MLX 6-bit 4B about 3.4 GB).
- **Weak at:** Needs an LLM runtime; fixed JSON chat prompt; very new.
- **Research note (no link, unverified):** Multiple GGUF re-quantisations and thousands of downloads on the Hub; no forum feedback found.
- **Links:** [Hugging Face](https://huggingface.co/UnimeType/Transliteration-2.0-4B)
- **Family** (as declared on Hugging Face): quantized from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Popularity:** 371 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “It converts romanized or ASCII-typed input across 12 languages (13 output modes) — Chinese Pinyin, Japanese Romaji (natural & kana), Hindi Hinglish, Arabic Arabizi, Russian, Greek, Vietnamese, Spanish, French, Portuguese, German, and Italian — while keeping inline English terms, @handles, URLs, code spans, file paths, numbers, and line breaks untouched.” [source](https://huggingface.co/UnimeType/Transliteration-2.0-4B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “UnimeType gives you one keyboard for all your languages — no switching keyboards across apps or mid-sentence.” [source](https://huggingface.co/UnimeType/Transliteration-2.0-4B)

### Unidecode

**library** · by Tomaz Solc · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-2.0-or-later · released 2001 · maintained

- **What it does:** Maps Unicode to rough ASCII using hand-tuned tables; Python port of Text::Unidecode.
- **Good at:** Slugs and search keys for Western text.
- **Weak at:** Lossy; CJK handled character by character; output can change between versions; GPL (text-unidecode is the alternative).
- **What people say:** Practitioners use the Python port to transliterate text to rough ASCII, with one calling it imperfect and lossy but fit for their purpose. Another recommends it, alongside gettext, for mapping stray characters such as U+2212 to ASCII, and a pull request improves Hebrew and Yiddish.
- **Links:** [Repo](https://github.com/avian2/unidecode)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8631383) · [2](https://news.ycombinator.com/item?id=8631349) · [3](https://news.ycombinator.com/item?id=41485282) · [4](https://github.com/avian2/unidecode/pull/68)
- **Popularity:** 611 GitHub stars · licence on record: GPL-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Surrogate pair encoding of "narrow" builds is not supported in Unidecode.” [source](https://github.com/avian2/unidecode)
- **Discussions that name it:** [1](https://github.com/avian2/unidecode/issues/71)

### uroman

**classical-method** · by USC ISI (Ulf Hermjakob) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: see repository LICENSE (not stated on page) · released 2018 · maintained

- **What it does:** Universal romaniser that turns text in almost any script into Latin letters using many-to-many character mappings and optional language codes; Python version 1.3.1.1 from June 2024.
- **Good at:** One tool across dozens of scripts; common preprocessing for multilingual speech and translation models.
- **Weak at:** Not reversible; does not add vowels to unvocalised Arabic or Hebrew; kanji treated as Chinese; CLI reloads data per call.
- **What people say:** Some NLP projects use it only for romanisation into Latin script. A GitHub issue reports that Chinese number characters, such as 千 with lcode zh, are not romanised.
- **Links:** [Repo](https://github.com/isi-nlp/uroman)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48840285) · [2](https://github.com/isi-nlp/uroman/issues/19)
- **Popularity:** 259 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “It converts text in any script to the standard Latin alphabet.” [source](https://github.com/isi-nlp/uroman)
- **Discussions that name it:** [1](https://github.com/isi-nlp/uroman/issues/11)

### vn-diacritic-vit5-base

**neural-model** · by nrl-ai · about 0.2B (ViT5-base) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (treat output as CC-BY-SA-4.0 per card) · released 2026 · active

- **What it does:** ViT5 fine-tune that restores Vietnamese tone and vowel marks to unaccented text; small and int8 ONNX variants are published too.
- **Good at:** Modern formal Vietnamese; OCR and no-IME text.
- **Weak at:** Truncates beyond 256 sub-word tokens; leans formal so chat text scores lower; not a spell-checker.
- **Research note (no link, unverified):** Hundreds of downloads; the card lists its limits clearly.
- **Links:** [Hugging Face](https://huggingface.co/nrl-ai/vn-diacritic-vit5-base)
- **Family** (as declared on Hugging Face): fine-tuned from [VietAI/vit5-base](https://huggingface.co/VietAI/vit5-base)
- **Popularity:** 362 recent downloads · licence on record: apache-2.0

### mt5-base-romanian-diacritics

**neural-model** · by community (iliemihai) · about 0.6B (mT5-base) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022 · stale

- **What it does:** mT5 seq2seq model for Romanian diacritic restoration.
- **Good at:** Romanian text stripped of diacritics.
- **Weak at:** Single-language; undocumented details.
- **Research note (no link, unverified):** A few hundred downloads and 5 likes.
- **Links:** [Hugging Face](https://huggingface.co/iliemihai/mt5-base-romanian-diacritics)
- **Popularity:** 5 Hugging Face likes · 274 recent downloads · licence on record: apache-2.0

## Where to watch

- github.com/AI4Bharat
- github.com/isi-nlp/uroman
- huggingface.co/dicta-il
- r/LanguageTechnology
- r/LearnJapanese
