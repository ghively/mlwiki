# Fuzzy string matching and text clean-up utilities

*Family: [Documents & text](README.md) · 17 entries · maturity: mature · researched 2026-12-02*

Fast, non-neural libraries that compare strings approximately, search many keywords at once, and repair or normalise broken text (mojibake, encodings, Unicode).

**Uses:** deduplicating names and addresses; keyword extraction and replacement at scale; fixing garbled text and unknown encodings; command palettes and fuzzy finders; data-cleaning pipelines

## State of play

RapidFuzz (C++ core with Python API) has largely replaced the GPL fuzzywuzzy, which is archived, and TheFuzz is its thin successor from the same lineage. For multi-keyword search, the old FlashText idea is now often replaced by pyahocorasick or the Rust-backed ahocorasick-rs, with FlashText itself unmaintained since 2025. ftfy fixes mojibake heuristically, while charset-normalizer and chardet guess encodings. Most of these are MIT, BSD or Apache; watch GPL-licensed pieces (Levenshtein, Unidecode, the old fuzzywuzzy). Open problems are Unicode edge cases: combining marks, normalisation forms and non-Latin scripts get mangled by default preprocessing in several libraries.

## What's still missing

No single permissively licensed, maintained library covers fuzzy matching, keyword search and Unicode repair together; Unicode correctness across scripts (combining marks, normalisation forms) is the main open weakness.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ahocorasick-rs](#ahocorasick-rs) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 | active |
| [anyascii and Unidecode](#anyascii-and-unidecode) | library | 50 MB | ≤16 GB | cpu | ISC (anyascii), GPL-2.0-or-later (Unidecode) | active |
| [chardet](#chardet) | library | 50 MB | ≤16 GB | cpu | 0BSD (current repo licence per GitHub) | active |
| [charset-normalizer](#charset-normalizer) | library | 50 MB | ≤16 GB | cpu | MIT | active |
| [clean-text](#clean-text) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [ftfy](#ftfy) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Fuse.js, uFuzzy and nucleo](#fusejs-ufuzzy-and-nucleo) | library | 50 MB | ≤16 GB | browser, cpu | Apache-2.0 (Fuse.js), MIT (uFuzzy), MPL-2.0 (nucleo) | active |
| [fzf](#fzf) | tool-app | 50 MB | ≤16 GB | cpu | MIT | active |
| [jellyfish](#jellyfish) | library | 50 MB | ≤16 GB | cpu | MIT | active |
| [Levenshtein (python-Levenshtein)](#levenshtein-python-levenshtein) | library | 50 MB | ≤16 GB | cpu | GPL-2.0-or-later | active |
| [pyahocorasick](#pyahocorasick) | library | 50 MB | ≤16 GB | cpu | BSD-3-Clause (some utilities public domain) | active |
| [RapidFuzz](#rapidfuzz) | library | 50 MB | ≤16 GB | cpu | MIT | active |
| [regex (Python module)](#regex-python-module) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 AND CNRI-Python | active |
| [TheFuzz](#thefuzz) | library | 50 MB | ≤16 GB | cpu | MIT | maintained |
| [FlashText](#flashtext) | library | 50 MB | ≤16 GB | cpu | MIT | stale |
| [fuzzywuzzy](#fuzzywuzzy) | library | 50 MB | ≤16 GB | cpu | GPL-2.0 | superseded |
| [textdistance](#textdistance) | library | 50 MB | ≤16 GB | cpu | MIT | stale |

## Entries

### ahocorasick-rs

**library** · by G-Research · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-04 · active

- **What it does:** Python wrapper of the Rust aho-corasick crate, presented as a faster alternative to pyahocorasick with matching-algorithm and memory/speed tuning options.
- **Good at:** Fast multi-pattern search over strings and bytes with leftmost-longest and overlapping modes.
- **Weak at:** Exact matching only.
- **What people say:** Users report a 'state identifier overflow' error when building an automaton from a very large pattern list, where pyahocorasick handled the same input. Other reports cover bogus values from find_matches_as_indexes, a panic on Korean text in find_matches_as_strings, and no pickle support.
- **Links:** [Repo](https://github.com/G-Research/ahocorasick_rs)
- **Discussion:** [1](https://github.com/G-Research/ahocorasick_rs/issues/62) · [2](https://github.com/G-Research/ahocorasick_rs/issues/83) · [3](https://github.com/G-Research/ahocorasick_rs/issues/51) · [4](https://github.com/G-Research/ahocorasick_rs/issues/41)
- **Popularity:** 239 GitHub stars · licence on record: Apache-2.0

### anyascii and Unidecode

**library** · by Hunter WB (anyascii); Tomaz Solc (Unidecode) · needs about 50 MB of memory (estimate) · runs on cpu · licence: ISC (anyascii), GPL-2.0-or-later (Unidecode) · released 2020-01 · active

- **What it does:** Transliterate Unicode text to plain ASCII; anyascii is the permissively licensed alternative to GPL Unidecode.
- **Good at:** ASCII-safe slugs and search keys.
- **Weak at:** Lossy; transliterations differ between libraries.
- **What people say:** Users asked for an exception list so some characters stay untouched, and for a replacement-character option instead of dropping unmappable characters. One reported that the NuGet package did not target .NET Standard 2.1.
- **Links:** [Repo](https://github.com/anyascii/anyascii)
- **Discussion:** [1](https://github.com/anyascii/anyascii/issues/11) · [2](https://github.com/anyascii/anyascii/issues/2) · [3](https://github.com/anyascii/anyascii/issues/5)
- **Popularity:** 429 GitHub stars · licence on record: ISC
- **Discussions that name it:** [1](https://github.com/anyascii/anyascii/issues/30) · [2](https://github.com/anyascii/anyascii/pull/13)

### chardet

**library** · by chardet maintainers · needs about 50 MB of memory (estimate) · runs on cpu · licence: 0BSD (current repo licence per GitHub) · released 2012-07 · active

- **What it does:** The classic Python character-encoding detector, a port of Mozilla's universal detector.
- **Good at:** Familiar standard tool.
- **Weak at:** Older heuristics; licence history has changed (LGPL earlier).
- **What people say:** One user found chardet over 99 percent confident that single-byte text was ISO-8859-2 when it was not. Another calls it quite good at guessing the intended encoding of a chunk of text, and the original author has publicly disputed the maintainers' right to relicense it.
- **Links:** [Repo](https://github.com/chardet/chardet)
- **Discussion:** [1](https://news.ycombinator.com/item?id=8188598) · [2](https://news.ycombinator.com/item?id=8188529) · [3](https://github.com/chardet/chardet/issues/327)
- **Popularity:** 2,689 GitHub stars · licence on record: 0BSD
- **Discussions that name it:** [1](https://github.com/chardet/chardet/issues/331)

### charset-normalizer

**library** · by Ahmed Tahri (jawah) · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2019-08 · active

- **What it does:** Encoding detector and decoder that picks the most plausible charset for bytes, used by the requests library.
- **Good at:** Fast, permissively licensed encoding detection.
- **Weak at:** Detection is probabilistic on short inputs.
- **What people say:** Users list it among go-to text utilities alongside ftfy and unidecode. A common issue is a RequestsDependencyWarning caused by an outdated charset_normalizer install, which users fix by upgrading the package.
- **Links:** [Repo](https://github.com/jawah/charset_normalizer)
- **Discussion:** [1](https://news.ycombinator.com/item?id=22041957) · [2](https://news.ycombinator.com/item?id=36525847)
- **Popularity:** 811 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=36525354) · [2](https://github.com/jawah/charset_normalizer/pull/183) · [3](https://github.com/jawah/charset_normalizer/issues/182)

### clean-text

**library** · by Johannes Filter (jfilter) · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-12 · maintained

- **What it does:** Python helper that bundles ftfy, optional Unidecode and regex replacements to normalise text, strip URLs, emails and phone numbers.
- **Good at:** One-call cleaning of scraped text.
- **Weak at:** Optional GPL Unidecode dependency pulls in GPL terms if installed.
- **What people say:** A user reported that a German-style phone number with a two-digit area code was not recognized, while a US-style number was caught.
- **Links:** [Repo](https://github.com/jfilter/clean-text)
- **Discussion:** [1](https://github.com/jfilter/clean-text/issues/10)
- **Popularity:** 1,032 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Preprocess your scraped data with clean-text to create a normalized text representation.” [source](https://github.com/jfilter/clean-text)
- **Discussions that name it:** [1](https://github.com/jfilter/clean-text/issues/35) · [2](https://github.com/jfilter/clean-text/issues/20) · [3](https://github.com/jfilter/clean-text/issues/19) · [4](https://github.com/jfilter/clean-text/pull/25)

### ftfy

**library** · by Robyn Speer (rspeer) · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2012-08 · maintained

- **What it does:** Fixes text for you: detects and repairs mojibake (text decoded with the wrong encoding), curly quotes and other Unicode oddities with explainable heuristics.
- **Good at:** Repairing garbled scraped text; explains each fix applied.
- **Weak at:** Heuristic, so it can miss rare encodings; last release in autumn 2024; Apache licence conflicts with GPL-2.0-only projects.
- **What people say:** A user asked for dual-licensing under GPLv2 because ClamAV is GPL-2.0-only; other issues are rare mojibake cases and dependency breakages.
- **Links:** [Repo](https://github.com/rspeer/python-ftfy) · [Home](https://ftfy.readthedocs.org)
- **Discussion:** [1](https://github.com/rspeer/python-ftfy/issues/239)
- **Popularity:** 4,067 GitHub stars
- **Discussions that name it:** [1](https://github.com/rspeer/python-ftfy/issues/18)

### Fuse.js, uFuzzy and nucleo

**library** · by Kiro Risk (Fuse); Leon Sorokin (uFuzzy); Helix project (nucleo) · needs about 50 MB of memory (estimate) · runs on browser, cpu · licence: Apache-2.0 (Fuse.js), MIT (uFuzzy), MPL-2.0 (nucleo) · released 2012 · active

- **What it does:** In-browser (Fuse.js, uFuzzy) and Rust (nucleo) fuzzy search libraries for search-as-you-type and command palettes.
- **Good at:** Client-side fuzzy search with no server.
- **Weak at:** Not meant for large-scale record linkage.
- **What people say:** Users report that the includeMatches option changes the shape of results, and that ranking can miss the obvious match, such as a versioned label query. Another request asked for highlighting of matched query text in results.
- **Links:** [Repo](https://github.com/krisk/Fuse)
- **Discussion:** [1](https://github.com/krisk/Fuse/issues/229) · [2](https://github.com/krisk/Fuse/issues/569) · [3](https://github.com/krisk/Fuse/issues/6)
- **Popularity:** 20,547 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Fuse.js is a lightweight, zero-dependency fuzzy-search library written in TypeScript.” [source](https://github.com/krisk/Fuse)
- **Discussions that name it:** [1](https://github.com/krisk/Fuse/pull/727) · [2](https://github.com/krisk/Fuse/issues/209)

### fzf

**tool-app** · by Junegunn Choi · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2013-10 · active

- **What it does:** General-purpose command-line fuzzy finder written in Go for filtering any list interactively.
- **Good at:** Interactive fuzzy selection in shells and editors.
- **Weak at:** A finder, not a library for scoring pairs.
- **What people say:** Users pipe any command's output into fzf, as in anycommand $(fzf), and bind it to a key to pick a file to open in vim, which works in tmux. One critic argues fzf mostly handles character omission rather than true fuzzy matching, and another compares it with QFC as a path-specific completer.
- **Links:** [Repo](https://github.com/junegunn/fzf)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9507942) · [2](https://news.ycombinator.com/item?id=9506909) · [3](https://news.ycombinator.com/item?id=9916841) · [4](https://news.ycombinator.com/item?id=9945596)
- **Popularity:** 84,753 GitHub stars · licence on record: MIT

### jellyfish

**library** · by James Turk · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2010-07 · active

- **What it does:** Approximate and phonetic string matching: Jaro-Winkler, Soundex, Metaphone, NYSIIS.
- **Good at:** Phonetic encodings for name matching.
- **Weak at:** English-centric phonetics.
- **What people say:** One question reports that jellyfish and pyjarowinkler return different Jaro-Winkler results for the same word pair.
- **Links:** [Repo](https://github.com/jamesturk/jellyfish)
- **Discussion:** [1](https://stackoverflow.com/questions/48428810)
- **Popularity:** 2,234 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/jamesturk/jellyfish/pull/62) · [2](https://github.com/jamesturk/jellyfish/pull/137) · [3](https://github.com/jamesturk/jellyfish/pull/76) · [4](https://github.com/jamesturk/jellyfish/pull/110)

### Levenshtein (python-Levenshtein)

**library** · by Max Bachmann (rapidfuzz) · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-2.0-or-later · released 2021-05 · active

- **What it does:** Edit-distance and string-similarity functions built on RapidFuzz's C++ core, the maintained successor to the old python-Levenshtein.
- **Good at:** Fast Levenshtein, Jaro and edit operations.
- **Weak at:** GPL licence can block commercial use; RapidFuzz exposes similar metrics under MIT.
- **What people say:** One thread asks which approach is faster for spell-checking words against a large medical dictionary, Levenshtein or difflib.
- **Links:** [Repo](https://github.com/rapidfuzz/Levenshtein)
- **Discussion:** [1](https://stackoverflow.com/questions/6690739)
- **Popularity:** 400 GitHub stars
- **Discussions that name it:** [1](https://github.com/rapidfuzz/Levenshtein/issues/39) · [2](https://github.com/rapidfuzz/Levenshtein/issues/22) · [3](https://news.ycombinator.com/item?id=9915654)

### pyahocorasick

**library** · by Wojciech Mula · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause (some utilities public domain) · released 2013-05 · active

- **What it does:** C implementation of the Aho-Corasick automaton for exact or approximate multi-pattern string search, usable as a dict-like trie and picklable.
- **Good at:** Counting or finding very large keyword sets in streams; a testimonial in its README describes searching a library of over 100,000 DNA guides.
- **Weak at:** Recent issues report memory-safety bugs in unpickling and edge-case string handling, so be careful with untrusted pickles; no word-boundary mode by default.
- **What people say:** Open issues include a heap overflow in unpickling an automaton and a heap-corruption report with mixed BMP and non-BMP strings, so treat pickles as untrusted.
- **Links:** [Repo](https://github.com/WojciechMula/pyahocorasick)
- **Discussion:** [1](https://github.com/WojciechMula/pyahocorasick/issues/226)
- **Popularity:** 1,139 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/WojciechMula/pyahocorasick/issues/50) · [2](https://github.com/WojciechMula/pyahocorasick/issues/51)

### RapidFuzz

**library** · by Max Bachmann (rapidfuzz) · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2020-02 · active

- **What it does:** Fast fuzzy string matching in Python and C++ built on Levenshtein distance, with a fuzzywuzzy-compatible ratio and process API plus distance metrics and edit operations.
- **Good at:** Speed on large candidate lists, many metrics, batch comparison and score cutoffs; the default recommendation for fuzzy matching.
- **Weak at:** Default preprocessing strips combining marks, which breaks scripts such as Hindi, Tamil and Sinhala unless you change the processor; Python fallback and C++ paths have had small behavioural differences.
- **What people say:** Maintainer is responsive; an open issue shows the combining-mark problem and the maintainer explains it was inherited from fuzzywuzzy's preprocessing.
- **Links:** [Repo](https://github.com/rapidfuzz/RapidFuzz) · [Home](https://rapidfuzz.github.io/RapidFuzz)
- **Discussion:** [1](https://github.com/rapidfuzz/RapidFuzz/issues/515)
- **Popularity:** 4,234 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41187129) · [2](https://news.ycombinator.com/item?id=26259678) · [3](https://news.ycombinator.com/item?id=50603331)

### regex (Python module)

**library** · by Matthew Barnett (mrab) · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 AND CNRI-Python · released 2010-02 · active

- **What it does:** Drop-in superset of Python's re module with approximate (fuzzy) matching, Unicode properties and nested sets.
- **Good at:** Fuzzy substring matching with error limits inside a regex.
- **Weak at:** Slower than RapidFuzz for scoring many candidates.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/regex/)

### TheFuzz

**library** · by SeatGeek · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2021-03 · maintained

- **What it does:** Renamed continuation of fuzzywuzzy offering ratio, partial ratio and process.extract helpers.
- **Good at:** Familiar API for older code.
- **Weak at:** Slower than RapidFuzz; little recent development (last push in early 2025).
- **What people say:** Issues are mostly about processor edge cases such as empty strings after preprocessing.
- **Links:** [Repo](https://github.com/seatgeek/thefuzz)
- **Discussion:** [1](https://github.com/seatgeek/thefuzz/issues/94)
- **Popularity:** 3,649 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/seatgeek/thefuzz/issues/59) · [2](https://github.com/seatgeek/thefuzz/issues/5)

### FlashText

**library** · by Vikash Singh (vi3k6i5) · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2017-08 · stale

- **What it does:** Replaces or extracts many keywords from text in one pass using the FlashText trie algorithm, described in an arXiv paper.
- **Good at:** Easy keyword extraction and replacement much faster than looping regexes.
- **Weak at:** Not updated since 2025-04; edge cases with Unicode normalisation such as combining letters; word-boundary based so no substring matching.
- **What people say:** A user reported a dotted-i combined letter not matching; another reader pointed out the strings were normalised differently, showing you must normalise input first.
- **Links:** [Repo](https://github.com/vi3k6i5/flashtext) · [Paper](https://arxiv.org/abs/1711.00046)
- **Discussion:** [1](https://github.com/vi3k6i5/flashtext/issues/143)
- **Popularity:** 5,714 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/vi3k6i5/flashtext/issues/109) · [2](https://github.com/vi3k6i5/flashtext/issues/43) · [3](https://github.com/vi3k6i5/flashtext/issues/44) · [4](https://github.com/vi3k6i5/flashtext/issues/35)

### fuzzywuzzy

**library** · by SeatGeek · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released unknown · superseded

- **What it does:** The original Python fuzzy matching library; repository is archived.
- **Good at:** Historical default in countless tutorials.
- **Weak at:** Archived, slow and GPL-licensed.
- **Research note (no link, unverified):** Superseded by TheFuzz and RapidFuzz.
- **Links:** [Repo](https://github.com/seatgeek/fuzzywuzzy)
- **Popularity:** 9,228 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9916293) · [2](https://github.com/seatgeek/fuzzywuzzy/issues/130) · [3](https://github.com/seatgeek/fuzzywuzzy/issues/218)

### textdistance

**library** · by life4 · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released 2017-05 · stale

- **What it does:** Pure-Python collection of more than thirty string-distance algorithms behind a uniform API.
- **Good at:** Trying many metrics quickly.
- **Weak at:** Slow unless optional backends are installed; no release since spring 2025.
- **Links:** [Repo](https://github.com/life4/textdistance)
- **Popularity:** 3,543 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “TextDistance -- python library for comparing distance between two or more sequences by many algorithms.” [source](https://github.com/life4/textdistance)
- **Discussions that name it:** [1](https://github.com/life4/textdistance/pull/77) · [2](https://github.com/life4/textdistance/pull/76)

## Where to watch

- github.com/rapidfuzz
- github.com/G-Research/ahocorasick_rs
- github.com/rspeer/python-ftfy
- r/Python for library comparisons
