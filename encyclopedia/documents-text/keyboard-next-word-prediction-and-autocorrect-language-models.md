# Keyboard next-word prediction and autocorrect language models

*Family: [Documents & text](README.md) · 14 entries · maturity: moving-fast · researched 2026-12-02*

Small on-device language models and dictionary or edit-distance engines that predict the next word, rank candidate corrections and fix typos while you type on a phone keyboard.

**Uses:** offline Android and iOS keyboards; autocorrect and next-word suggestions; spell checking inside apps and editors; text-entry research

## State of play

Most open keyboards (HeliBoard, OpenBoard, AnySoftKeyboard, FlorisBoard) still rely on dictionary, n-gram and edit-distance prediction. The notable change is FUTO Keyboard, which ships a tiny transformer language model (about 36M parameters, GGUF) alongside the AOSP engine to rank corrections and next words; the official docs say the transformer works for English only. Community members have trained and shared FUTO-compatible models for French, Russian and German, and a long-running issue asks for more languages, though a maintainer warned that the prediction system is being reworked and custom-trained models may stop working. Outside keyboards, classical tools such as SymSpell, JamSpell and the Python Norvig-style libraries remain the practical choices for spell correction, while neural spell checkers like NeuSpell have gone quiet.

## What's still missing

No open multilingual on-device keyboard LM maintained by a vendor; FUTO's official transformer is English-only per its docs and community models are single-author. No standard training recipe, test set or licence for keyboard LMs.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AnySoftKeyboard](#anysoftkeyboard) | tool-app | 0.1 GB | ≤16 GB | phone | Apache-2.0 | active |
| [autocorrect (Python)](#autocorrect-python) | library | 50 MB | ≤16 GB | cpu | LGPL-3.0 | maintained |
| [Community FUTO keyboard LMs (French, Russian, German)](#community-futo-keyboard-lms-french-russian-german) | neural-model | 0.1 GB | ≤16 GB | phone | varies: CC-BY-SA-4.0 (fr, ru), MIT (de) | active |
| [FlorisBoard](#florisboard) | tool-app | 0.1 GB | ≤16 GB | phone | Apache-2.0 | active |
| [FUTO Keyboard (transformer LM)](#futo-keyboard-transformer-lm) | tool-app | 0.1 GB | ≤16 GB | phone | FUTO Source First License 1.1: source-available; you may use it for any purpose but may modify or redistribute only non-commercially. Paid app per docs ($6.99 via FUTO Pay or $11.99 via Google Play, 'pay it if you like it'); no licence key. | active |
| [HeliBoard](#heliboard) | tool-app | 0.1 GB | ≤16 GB | phone | GPL-3.0 | active |
| [Hunspell and Nuspell](#hunspell-and-nuspell) | library | 50 MB | ≤16 GB | cpu, phone, browser | LGPL-2.1 (Hunspell), LGPL-3.0 (Nuspell) | active |
| [Onit Keyboard LM (English)](#onit-keyboard-lm-english) | neural-model | 0.1 GB | ≤16 GB | phone | Apache-2.0 | active |
| [pyspellchecker](#pyspellchecker) | library | 50 MB | ≤16 GB | cpu | MIT | maintained |
| [SymSpell (and symspellpy)](#symspell-and-symspellpy) | classical-method | 0.1 GB | ≤16 GB | cpu, browser | MIT | active |
| [JamSpell](#jamspell) | classical-method | 0.5 GB | ≤16 GB | cpu | MIT | stale |
| [NeuSpell](#neuspell) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [OpenBoard](#openboard) | tool-app | 0.1 GB | ≤16 GB | phone | GPL-3.0 | stale |
| [spelling-correction-english-base](#spelling-correction-english-base) | neural-model | 0.4 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### AnySoftKeyboard

**tool-app** · by AnySoftKeyboard community · needs about 0.1 GB of memory (estimate) · runs on phone · licence: Apache-2.0 · released 2012-04 · active

- **What it does:** Long-running open-source Android keyboard with dictionary prediction and many language packs.
- **Good at:** Wide language-pack support and a long history.
- **Weak at:** Classical prediction only.
- **What people say:** Users like AnySoftKeyboard's alternative-layout support for Dvorak and Workman and its one-touch toggle to switch off autocorrect briefly. Another notes it has glide typing with long-press symbols and a split or corner layout for large screens.
- **Links:** [Repo](https://github.com/AnySoftKeyboard/AnySoftKeyboard)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46772496) · [2](https://news.ycombinator.com/item?id=41802099) · [3](https://news.ycombinator.com/item?id=41003715)
- **Popularity:** 3,402 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42403813) · [2](https://news.ycombinator.com/item?id=41797047) · [3](https://github.com/AnySoftKeyboard/AnySoftKeyboard/issues/690)

### autocorrect (Python)

**library** · by filyp · needs about 50 MB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2020-05 · maintained

- **What it does:** Norvig-style Python spell corrector with built-in word lists for twelve languages; Speller can fix whole sentences.
- **Good at:** One-line install and use; many languages.
- **Weak at:** Word-level frequency correction without context; LGPL licence.
- **What people say:** One contributor tried adding a Spanish word list by following the README steps, but the Speller did not work properly with it.
- **Links:** [Repo](https://github.com/filyp/autocorrect)
- **Discussion:** [1](https://github.com/filyp/autocorrect/pull/1)
- **Popularity:** 501 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/filyp/autocorrect/issues/45) · [2](https://github.com/filyp/autocorrect/issues/53) · [3](https://github.com/filyp/autocorrect/pull/33)

### Community FUTO keyboard LMs (French, Russian, German)

**neural-model** · by community (baltoche, soKKett, VerbalJungle and others) · about 36M to 41M params · needs about 0.1 GB of memory (estimate) · runs on phone · licence: varies: CC-BY-SA-4.0 (fr, ru), MIT (de) · released 2026-11 · active

- **What it does:** Llama-style transformer LMs in GGUF format trained from scratch to match FUTO's official English model, so FUTO Keyboard can use them for next-word prediction and autocorrect in other languages.
- **Good at:** Fills the multilingual gap that the official app does not cover yet; small enough for phones.
- **Weak at:** Single-author models of unknown quality; may break if FUTO changes its architecture; training data provenance varies.
- **What people say:** Posted as working examples in the multi-language transformer issue (Russian 36M, German 40.7M with QWERTZ autocorrect); other users request Hungarian and Polish.
- **Links:** [Hugging Face](https://huggingface.co/soKKett/futo-keyboard-lm-ru) · [Repo](https://github.com/VerbalJungle/FUTO-Transformer-DE)
- **Discussion:** [1](https://github.com/futo-org/android-keyboard/issues/1212)
- **Popularity:** 14 GitHub stars · 539 recent downloads · licence on record: cc-by-sa-4.0
- **Discussions that name it:** [1](https://github.com/VerbalJungle/FUTO-Transformer-DE/issues/1)

### FlorisBoard

**tool-app** · by florisboard community · needs about 0.1 GB of memory (estimate) · runs on phone · licence: Apache-2.0 · released 2020-04 · active

- **What it does:** Open-source Android keyboard project with dictionary-based suggestions.
- **Good at:** Permissive licence and active development.
- **Weak at:** No neural prediction model.
- **What people say:** Users call FlorisBoard a nice FOSS option with a one-handed mode that works well, though some features are still in progress. The main complaint is the lack of swipe gesture typing, which one user called a dealbreaker.
- **Links:** [Repo](https://github.com/florisboard/florisboard)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49374605) · [2](https://news.ycombinator.com/item?id=47236214) · [3](https://news.ycombinator.com/item?id=45299246)
- **Popularity:** 8,824 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/florisboard/florisboard/issues/2362)

### FUTO Keyboard (transformer LM)

**tool-app** · by FUTO · about 36M (community description of the official English model) params · needs about 0.1 GB of memory (estimate) · runs on phone · licence: FUTO Source First License 1.1: source-available; you may use it for any purpose but may modify or redistribute only non-commercially. Paid app per docs ($6.99 via FUTO Pay or $11.99 via Google Play, 'pay it if you like it'); no licence key. · released 2024-05 · active

- **What it does:** Android keyboard forked from AOSP LatinIME that runs a small transformer language model on-device to improve next-word prediction and autocorrect, fully offline, with adjustable transformer strength and correction threshold.
- **Good at:** Privacy-first offline prediction and autocorrect for English, tunable strength, optional offline voice input with Whisper-family and other models.
- **Weak at:** Transformer LM only for English in the official docs; slow on low-end phones (docs advise turning it off); custom-trained models may break after the planned prediction rework; not OSI open source.
- **What people say:** A pinned issue asks for transformer models for more languages and has dozens of comments; community members post their own trained models. A maintainer cautions that the prediction system is being reworked, so custom transformers may stop working. Bug reports exist on nearby-key typo correction with the transformer enabled.
- **Links:** [Repo](https://github.com/futo-org/android-keyboard) · [Home](https://keyboard.futo.org/)
- **Discussion:** [1](https://github.com/futo-org/android-keyboard/issues/1212) · [2](https://github.com/futo-org/android-keyboard/issues/2431)
- **Popularity:** 3,550 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50408859) · [2](https://news.ycombinator.com/item?id=50408746)

### HeliBoard

**tool-app** · by Helium314 and contributors · needs about 0.1 GB of memory (estimate) · runs on phone · licence: GPL-3.0 · released 2022-03 · active

- **What it does:** Privacy-focused open-source Android keyboard based on AOSP and OpenBoard, with no internet permission and user-loadable dictionaries for suggestions and spell check.
- **Good at:** Offline prediction from dictionaries, customisable layouts, widespread F-Droid use; FUTO's docs say its AOSP dictionaries are compatible.
- **Weak at:** No neural language model; suggestion quality depends on dictionary quality.
- **What people say:** Users like that HeliBoard is customizable and open source under GPL3, and one says it offers symbol keys without shifting. Several find its autocorrect unreliable: it garbles text after a missed space or a long unfamiliar word and sometimes turns 'a' into 'and', and one user switched to Gboard.
- **Links:** [Repo](https://github.com/Helium314/HeliBoard)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49591777) · [2](https://news.ycombinator.com/item?id=49594027) · [3](https://news.ycombinator.com/item?id=49591956) · [4](https://news.ycombinator.com/item?id=49592222)
- **Popularity:** 6,739 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “HeliBoard is a privacy-conscious and customizable open-source keyboard, based on AOSP / OpenBoard.” [source](https://github.com/Helium314/HeliBoard)

### Hunspell and Nuspell

**library** · by Hunspell and Nuspell projects · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: LGPL-2.1 (Hunspell), LGPL-3.0 (Nuspell) · released 2015 · active

- **What it does:** Affix-and-dictionary spell checkers behind LibreOffice, Firefox and many Linux apps; Nuspell is a C++ rewrite compatible with Hunspell dictionaries.
- **Good at:** Rich morphology support for agglutinative languages and a huge catalogue of dictionaries.
- **Weak at:** Rule-based; suggestions are not ranked by context.
- **What people say:** Users report Hunspell 1.4.1 ran much slower than 1.3.3 on large directories of HTML files, and bug reports cover wrong Hungarian suffix handling, Nepali ICONV rules and a missing get_wordchars call needed for 1.4 compatibility.
- **Links:** [Repo](https://github.com/hunspell/hunspell)
- **Discussion:** [1](https://github.com/hunspell/hunspell/issues/406) · [2](https://github.com/hunspell/hunspell/issues/403) · [3](https://github.com/hunspell/hunspell/issues/431)
- **Popularity:** 2,633 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37350267)

### Onit Keyboard LM (English)

**neural-model** · by getonit (community) · 40M params · needs about 0.1 GB of memory (estimate) · runs on phone · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** 40M-parameter English decoder-only model with 16K BPE vocabulary, exported to CoreML fp16 for next-word prediction in an iOS keyboard.
- **Good at:** A clear open recipe (architecture, data, training run) for an iOS-sized prediction model.
- **Weak at:** English only; expects prompts without trailing whitespace; trained on subtitle and curated text, not real typing logs.
- **Research note (no link, unverified):** The card notes it replaced a bilingual model that leaked French tokens into English suggestions.
- **Links:** [Hugging Face](https://huggingface.co/getonit/Keyboard-LM)
- **Popularity:** 2 Hugging Face likes · 196 recent downloads · licence on record: apache-2.0

### pyspellchecker

**library** · by barrust · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2018-02 · maintained

- **What it does:** Pure-Python Levenshtein-based spell checker using frequency word lists.
- **Good at:** Dependency-free simple correction.
- **Weak at:** Slower than SymSpell on large dictionaries; no context.
- **What people say:** Users report several breakages: a 0.2.0 release that did not run on Python 3, a 'dictionary language does not exist' error after packaging to an exe, and jsonDecode errors on initialization. A user with a small custom corpus found it preferred less frequent words over high-frequency ones, and Windows encoding problems with German text persisted in 0.5.1.
- **Links:** [Repo](https://github.com/barrust/pyspellchecker)
- **Discussion:** [1](https://github.com/barrust/pyspellchecker/issues/24) · [2](https://github.com/barrust/pyspellchecker/issues/64) · [3](https://github.com/barrust/pyspellchecker/issues/68) · [4](https://github.com/barrust/pyspellchecker/issues/114) · [5](https://github.com/barrust/pyspellchecker/issues/53)
- **Popularity:** 793 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/barrust/pyspellchecker/issues/67)

### SymSpell (and symspellpy)

**classical-method** · by Wolf Garbe; symspellpy by mammothb · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2014-03 · active

- **What it does:** Spelling correction and fuzzy search using the Symmetric Delete algorithm: it only generates deletes, pre-computes them, and so is vastly faster than classic edit-distance candidate generation; symspellpy is the Python port.
- **Good at:** Very fast single-word correction and word segmentation from a frequency dictionary; ports to many languages.
- **Weak at:** Not context-aware by itself; needs a good frequency dictionary; memory grows with edit distance and dictionary size.
- **What people say:** Practitioners use SymSpell as the spelling-correction step, such as a custom implementation in a locally hosted proofreading tool and the Urik on-device keyboard. Its author disputed a rival's accuracy comparison, saying the maximum edit distance must be set to 3 to correct distance-3 typos.
- **Links:** [Repo](https://github.com/wolfgarbe/SymSpell) · [Home](https://seekstorm.com/blog/1000x-spelling-correction/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50487403) · [2](https://news.ycombinator.com/item?id=46221227) · [3](https://news.ycombinator.com/item?id=46910564)
- **Popularity:** 3,497 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The Symmetric Delete spelling correction algorithm reduces the complexity of edit candidate generation and dictionary lookup for a given Damerau-Levenshtein distance.” [source](https://github.com/wolfgarbe/SymSpell)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Lookup provides a very fast spelling correction of single words.” [source](https://github.com/wolfgarbe/SymSpell)
- **Discussions that name it:** [1](https://github.com/wolfgarbe/SymSpell/issues/26)

### JamSpell

**classical-method** · by bakwc · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017-11 · stale

- **What it does:** C++ context-aware spell checker using an n-gram language model with bindings for Python and other languages; the paid JamSpellPro adds a gradient-boosted ranker.
- **Good at:** Uses surrounding words to choose among candidates; fast.
- **Weak at:** Open version unchanged since 2024; you must train or download a model per language; the improved Pro version is not the open release.
- **What people say:** Users report pip installation failing on macOS Big Sur even with SWIG installed through Homebrew, and ask how to train it for a non-Latin language such as Hindi, including what to use in place of the English alphabet file.
- **Links:** [Repo](https://github.com/bakwc/JamSpell)
- **Discussion:** [1](https://stackoverflow.com/questions/68589256) · [2](https://stackoverflow.com/questions/65758602)
- **Popularity:** 666 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/bakwc/JamSpell/issues/53) · [2](https://github.com/bakwc/JamSpell/issues/133) · [3](https://github.com/bakwc/JamSpell/issues/65) · [4](https://github.com/bakwc/JamSpell/issues/24)

### NeuSpell

**neural-model** · by neuspell (Jain et al.) · varies by checkpoint (BERT-class) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-07 · stale

- **What it does:** Toolkit of neural spelling-correction models (BERT, ELMo and CNN-LSTM variants) with checkpoints and noising tools.
- **Good at:** Context-aware correction in sentences.
- **Weak at:** Last updated 2023; too heavy for keyboards.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/neuspell/neuspell)
- **Popularity:** 717 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “NeuSpell is an open-source toolkit for context sensitive spelling correction in English.” [source](https://github.com/neuspell/neuspell)

### OpenBoard

**tool-app** · by OpenBoard team · needs about 0.1 GB of memory (estimate) · runs on phone · licence: GPL-3.0 · released 2019-12 · stale

- **What it does:** AOSP-based open Android keyboard that HeliBoard forked from.
- **Good at:** Simple, privacy-respecting baseline.
- **Weak at:** Repo has seen no pushes since mid-2024.
- **Research note (no link, unverified):** Users have moved to HeliBoard for maintenance.
- **Links:** [Repo](https://github.com/openboard-team/openboard)
- **Popularity:** 2,765 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/openboard-team/openboard/issues/787) · [2](https://github.com/openboard-team/openboard/issues/439) · [3](https://github.com/openboard-team/openboard/issues/3) · [4](https://github.com/openboard-team/openboard/issues/35) · [5](https://github.com/openboard-team/openboard/issues/279)

### spelling-correction-english-base

**neural-model** · by oliverguhr (community) · 139M params · needs about 0.4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-05 · stale

- **What it does:** Seq2seq model that rewrites noisy English text into corrected text; sibling German and multilingual models exist.
- **Good at:** Sentence-level correction of typos and casing.
- **Weak at:** Hub downloads are low; too large for per-keystroke use.
- **Research note (no link, unverified):** Liked on the Hub (dozens of likes).
- **Links:** [Hugging Face](https://huggingface.co/oliverguhr/spelling-correction-english-base)
- **Popularity:** 77 Hugging Face likes · 917 recent downloads · licence on record: mit

## Where to watch

- github.com/futo-org/android-keyboard
- github.com/Helium314/HeliBoard
- r/FUTO and r/androidapps for keyboard news
- Hugging Face tag futo-keyboard
- github.com/wolfgarbe/SymSpell
