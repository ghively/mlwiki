# Spelling and grammar checking

*Family: [Documents & text](README.md) · 19 entries · maturity: mature · researched 2026-12-02*

Finds and fixes typos, spelling mistakes and grammatical errors in text, either with rules and dictionaries or with sequence-tagging and generative models.

**Uses:** Offline Grammarly-style checking in editors and browsers; Cleaning OCR and ASR output; Linting prose and source-code comments; Proofreading non-native writing; Preprocessing text for search or NLP

## State of play

The dependable local tools are still rule and dictionary based: LanguageTool (multilingual, Java, heavy on RAM and optional n-gram data), Harper (English only, Rust, milliseconds and tens of MB), Hunspell and Nuspell for spelling, SymSpell and typos for fast edit-distance work. Neural grammar-error-correction research models (GECToR, CoEdIT, T5 correctors) peaked around 2020-2023 and are mostly stale or non-commercial. The newer move is small instruct LLMs as proofreaders: a 2026 hand-built test of Qwen3.5-4B and Gemma 4 E2B/E4B found them good for everyday proofreading but behind the cheapest cloud models, and the failure modes are specific: over-editing clean text, missing wrong words inside idioms, correcting quoted errors, and obeying commands inside the text. Browser extensions already use Chrome's built-in Gemma Nano through the Prompt API. Open problems are precision (not touching correct text), non-English coverage outside LanguageTool, and the lack of a small open model purpose-built for modern grammar correction.

## What's still missing

There is no small open model purpose-trained for modern grammar correction that matches prompted LLMs on fluency while keeping their precision; non-English grammar checking outside LanguageTool is thin, and permissively licensed GEC data and models are scarce.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Fine-tuned small grammar LLMs (LFM2-700M, SmolLM2-135M, Qwen3.5-0.8B proofreaders, Qwen3.6 grammar distill)](#fine-tuned-small-grammar-llms-lfm2-700m-smollm2-135m-qwen35-08b-proofreaders-qwen36-grammar-distill) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | mostly Apache-2.0 or MIT; check each card | active |
| [flan-t5-large-grammar-synthesis (and base, small, XL)](#flan-t5-large-grammar-synthesis-and-base-small-xl) | neural-model | 1.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (model) with CC-BY-NC-SA-4.0 training data; Hub tags list both | maintained |
| [Harper](#harper) | tool-app | 50 MB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [Hunspell and Nuspell](#hunspell-and-nuspell) | library | 50 MB | ≤16 GB | cpu, mcu, phone, browser | LGPL-2.1 (Hunspell, multi-licensed); LGPL-3.0 (Nuspell) | active |
| [LanguageTool](#languagetool) | tool-app | 2 GB | ≤16 GB | cpu | LGPL-2.1 | active |
| [proselint](#proselint) | library | 50 MB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [pyspellchecker](#pyspellchecker) | library | 50 MB | ≤16 GB | cpu | MIT | maintained |
| [Qwen3.5-4B and Gemma 4 E2B/E4B as proofreaders](#qwen35-4b-and-gemma-4-e2be4b-as-proofreaders) | neural-model | 2.5 GB | ≤16 GB | nvidia, apple, cpu, phone | Apache-2.0 (both on the Hub) | active |
| [SAGE spelling correction](#sage-spelling-correction) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [SymSpell](#symspell) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu, phone | MIT | active |
| [typos](#typos) | tool-app | 50 MB | ≤16 GB | cpu | Apache-2.0 / MIT | active |
| [Vale](#vale) | tool-app | 50 MB | ≤16 GB | cpu | MIT | active |
| [CoEdIT (small, large, xl, xxl)](#coedit-small-large-xl-xxl) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-NC-4.0 (non-commercial); jbochi's coedit-small is Apache-2.0 | stale |
| [GECToR](#gector) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [JamSpell](#jamspell) | classical-method | 0.2 GB | ≤16 GB | cpu | MIT | stale |
| [Neuspell](#neuspell) | library | 0.5 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [nlprule](#nlprule) | library | 0.1 GB | ≤16 GB | cpu, browser | MIT or Apache-2.0 (code); bundled binaries LGPL-2.1 from LanguageTool 5.2 | stale |
| [spelling-correction-english-base (and German, multilingual)](#spelling-correction-english-base-and-german-multilingual) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia | MIT (English and multilingual); Apache-2.0 (German) | stale |
| [T5 grammar correctors (vennify t5-base, Gramformer-style, visheratin efficient-mini/tiny)](#t5-grammar-correctors-vennify-t5-base-gramformer-style-visheratin-efficient-minitiny) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, browser | CC-BY-NC-SA-4.0 (vennify); MIT (visheratin) | superseded |

## Entries

### Fine-tuned small grammar LLMs (LFM2-700M, SmolLM2-135M, Qwen3.5-0.8B proofreaders, Qwen3.6 grammar distill)

**neural-model** · by community · 0.14B-8B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: mostly Apache-2.0 or MIT; check each card · released 2025-2026 · active

- **What it does:** A growing pile of GGUF and MLX fine-tunes of small LLMs specialised for grammar correction or proofreading, with sizes down to 135M.
- **Good at:** Fit existing llama.cpp or MLX tooling; fast on CPU.
- **Weak at:** Little documentation or evaluation; one-author projects; prone to the same over-editing as prompted LLMs.
- **Research note (no link, unverified):** Usage is visible only through modest download counts.
- **Links:** [Hugging Face](https://huggingface.co/thangalin/Qwen3.6-Grammar-Distill-GGUF)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.6 (35B-A3B)](../ecosystems-hubs-catalogs/ollama-library.md#qwen36-35b-a3b)
- **Popularity:** 3 Hugging Face likes · 539 recent downloads · licence on record: apache-2.0

### flan-t5-large-grammar-synthesis (and base, small, XL)

**neural-model** · by pszemraj · 783M (large); base and small variants params · needs about 1.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (model) with CC-BY-NC-SA-4.0 training data; Hub tags list both · released 2022-11 · maintained

- **What it does:** A FLAN-T5 fine-tune on an expanded JFLEG set that rewrites text with many errors (for example ASR transcripts) in one pass, leaving correct text unchanged; ONNX and GGUF builds exist.
- **Good at:** Cleaning noisy transcripts and heavily broken text; runs on CPU; small and base variants for speed.
- **Weak at:** Author says it is a work in progress and outputs should be checked; best on 2-3 sentence chunks; domain terminology may not be corrected; dataset licence is non-commercial.
- **Research note (no link, unverified):** Hub shows about 2.8M downloads and 95 likes, many Spaces wrap it.
- **Links:** [Hugging Face](https://huggingface.co/pszemraj/flan-t5-large-grammar-synthesis)
- **Popularity:** 95 Hugging Face likes · 1,204 recent downloads · licence on record: cc-by-nc-sa-4.0

### Harper

**tool-app** · by Automattic (Elijah Potter) · n/a (Rust rule engine) params · needs about 50 MB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2024 · active

- **What it does:** A privacy-first, offline English grammar checker with a language server (harper-ls), a WASM library (harper.js), an Obsidian plugin and editor integrations; its README claims millisecond linting and a small fraction of LanguageTool's memory.
- **Good at:** Instant feedback in editors, tiny memory, runs in a browser, no data leaves the machine.
- **Weak at:** English only; much narrower rule coverage than LanguageTool; its speed and memory claims are the author's own.
- **What people say:** A comparison roundup repeats that Harper suits fast private English checking while LanguageTool is the multilingual option; the repo has grown very popular (18k+ GitHub stars).
- **Links:** [Repo](https://github.com/Automattic/harper) · [Home](https://writewithharper.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41754724) · [2](https://typlx.com/blog/best-open-source-grammar-checkers.html)
- **Popularity:** 18,134 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Automattic/harper/issues/2654)

### Hunspell and Nuspell

**library** · by Hunspell and Nuspell projects · n/a (dictionary plus affix rules) params · needs about 50 MB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: LGPL-2.1 (Hunspell, multi-licensed); LGPL-3.0 (Nuspell) · released 2002 (Hunspell) · active

- **What it does:** Dictionary-based spell checkers with morphological affix handling; the spelling engine in LibreOffice, Firefox and many editors, with Nuspell as a modern C++ reimplementation.
- **Good at:** Handles agglutinative and compounding languages through affix rules; hundreds of dictionaries; negligible resources.
- **Weak at:** No context or grammar; real-word errors pass.
- **What people say:** Users report bugs and regressions: one found a Hunspell 1.4.1 release much slower than 1.3.3 on large HTML directories, a v1.4 API call missing from the 1.5 release broke Sigil, and Hungarian and Nepali handling has failed on suffix and iconv rules. A commenter describes nspell as the closest JavaScript port, though still only partial.
- **Links:** [Repo](https://github.com/hunspell/hunspell) · [Home](https://github.com/nuspell/nuspell)
- **Discussion:** [1](https://github.com/hunspell/hunspell/issues/406) · [2](https://github.com/hunspell/hunspell/issues/431) · [3](https://github.com/hunspell/hunspell/issues/403) · [4](https://github.com/hunspell/hunspell/issues/366) · [5](https://news.ycombinator.com/item?id=25790531)
- **Popularity:** 2,633 GitHub stars · licence on record: LGPL-2.1

### LanguageTool

**tool-app** · by LanguageTool community (Daniel Naber and contributors) · n/a (rules plus optional n-gram data) params · needs about 2 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 · released 2003 · active

- **What it does:** A Java rule-based grammar, style and spelling checker for roughly 25-30 languages, self-hostable as a local HTTP server; the engine behind LTeX editor integrations and many browser add-ons.
- **Good at:** Multilingual coverage, user-writable rules, mature ecosystem; the standard self-hosted Grammarly alternative.
- **Weak at:** RAM-hungry; the free self-hosted build lacks the premium features and needs routinely refreshed n-gram data to match the free tier; reports of false positives; rule-based so no 'make it more professional' rewriting.
- **What people say:** HN users call it the obvious self-hosted choice and love adding their own rules, but others note self-hosting gives only the basic version, resource use is significant with n-grams, and some find many false positives. One commenter pointed out that grammar checkers are still driven by rule engines rather than neural nets.
- **Links:** [Repo](https://github.com/languagetool-org/languagetool) · [Home](https://languagetool.org/dev)
- **Discussion:** [1](https://news.ycombinator.com/item?id=32236608) · [2](https://news.ycombinator.com/item?id=30379593) · [3](https://news.ycombinator.com/item?id=30378262)
- **Popularity:** 15,322 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9715472) · [2](https://github.com/languagetool-org/languagetool/issues/8012) · [3](https://github.com/languagetool-org/languagetool/issues/6942)

### proselint

**library** · by amperser / Codeberg · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released unknown · maintained

- **What it does:** A Python linter for English prose style (cliches, hedging, jargon, redundancy, weasel words) with CLI and library use and JSON output; checks are grouped in modules you can toggle.
- **Good at:** Opinionated style hints in editors and CI with no model download.
- **Weak at:** English only; encodes style opinions, not grammar; several editor plugins archived; the GitHub page is a mirror of the Codeberg home.
- **What people say:** Users like proselint as a flag-and-decide style checker for English prose, but find it awkward in Markdown because it lints code blocks and is not file-format aware, a gap they say Vale covers out of the box. One commenter notes it had been inactive for at least three years, and Vale is the usual alternative.
- **Links:** [Repo](https://github.com/amperser/proselint)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37372512) · [2](https://news.ycombinator.com/item?id=25925202) · [3](https://news.ycombinator.com/item?id=44435488)
- **Popularity:** 4,605 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “We devised a simple solution: proselint, a linter for English prose.” [source](https://github.com/amperser/proselint)

### pyspellchecker

**library** · by Tyler Barrus · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** A pure-Python Norvig-style spell checker: candidates within edit distance 1 or 2 are ranked by word frequency, with built-in dictionaries for English, Spanish, French, Portuguese, German, Italian, Russian, Arabic, Basque, Latvian, Dutch and Persian.
- **Good at:** Dead-simple dependency-light spell correction with custom word lists.
- **Weak at:** No context awareness; distance 2 is slow on long words; frequency lists come from subtitles and contain noise.
- **What people say:** Users report that the pure-Python checker picks lower-frequency words over high-frequency ones on small custom corpora, throws a JSON decode error on initialisation, and does not recognise emoticons such as :) as valid. A packaged executable failed with a missing-dictionary error, and German text on Windows came out mangled by encoding problems.
- **Links:** [Repo](https://github.com/barrust/pyspellchecker)
- **Discussion:** [1](https://github.com/barrust/pyspellchecker/issues/68) · [2](https://github.com/barrust/pyspellchecker/issues/114) · [3](https://github.com/barrust/pyspellchecker/issues/67) · [4](https://github.com/barrust/pyspellchecker/issues/64) · [5](https://github.com/barrust/pyspellchecker/issues/53)
- **Popularity:** 793 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/barrust/pyspellchecker/issues/24)

### Qwen3.5-4B and Gemma 4 E2B/E4B as proofreaders

**neural-model** · by Alibaba Qwen / Google · 4B (Qwen3.5-4B) and 2B/4B effective (Gemma 4 E2B/E4B) params · needs about 2.5 GB of memory (estimate) · runs on nvidia, apple, cpu, phone · licence: Apache-2.0 (both on the Hub) · released 2026-02 · active

- **What it does:** General small LLMs prompted to correct grammar and spelling and return only the fixed text; Chrome's built-in Gemma Nano is used the same way by extensions like Grammit.
- **Good at:** Everyday proofreading with good fluency, no extra model to ship; E4B catches more errors while Qwen edits more conservatively.
- **Weak at:** Over-edits clean text (capitalising casual chat, adding Oxford commas, switching British to American spelling), misses wrong words inside idioms and eggcorns, 'corrects' quoted or \[sic\] errors, can obey instructions hidden in the text, and occasionally drops a negation.
- **What people say:** A developer's 401-case test on an M2 Max found both about equal and 5-7 points behind the cheapest cloud models; an HN commenter building a macOS checker summarised the failure modes above. The Grammit extension author uses prompting on Gemma 3n rather than fine-tuning.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-E4B-it) · [Home](https://meboki.com/local-llm-grammar-benchmark)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-E4B](https://huggingface.co/google/gemma-4-E4B); others here built on it: [OpenVINO model hub on Hugging Face (LLMs, Whisper, Kokoro, rerankers as -ov repos)](../ecosystems-hubs-catalogs/intel-geti-and-openvino-open-model-zoo.md#openvino-model-hub-on-hugging-face-llms-whisper-kokoro-rerankers-as--ov-repos), [Gemma-4-E4B Godot (bekoozkan)](../mid-size-single-job-llms/engine-verified-language-coders.md#gemma-4-e4b-godot-bekoozkan), [HeliosLM HDL E4B](../mid-size-single-job-llms/hardware-description-verilog-rtl-coders.md#helioslm-hdl-e4b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50721766) · [2](https://news.ycombinator.com/item?id=45053553)
- **Popularity:** 1,984 Hugging Face likes · 3,782,915 recent downloads · licence on record: apache-2.0

### SAGE spelling correction

**neural-model** · by AI Forever · 95M (distilled FRED-T5) to 1.2B (M2M100) params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-04 · maintained

- **What it does:** A toolkit for Russian and English spelling correction with pretrained correctors, synthetic error generators (SBSC and Augmentex) and evaluation metrics; accepted to EACL 2024.
- **Good at:** The best-documented open spelling corrector for Russian, with a small distilled option.
- **Weak at:** Only Russian and English; zero-shot results are far weaker than fine-tuned ones; large models can exhaust Colab memory.
- **Research note (no link, unverified):** Used as the reference for Russian spelling work.
- **Links:** [Hugging Face](https://huggingface.co/ai-forever/sage-fredt5-large) · [Repo](https://github.com/ai-forever/sage)
- **Popularity:** 170 GitHub stars · 19 Hugging Face likes · 1,869 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “The model corrects spelling and punctuation errors and typos by bringing all the words in the text to the norm of the Russian language.” [source](https://huggingface.co/ai-forever/sage-fredt5-large)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47008160)

### SymSpell

**classical-method** · by Wolf Garbe · n/a (symmetric delete edit-distance lookup) params · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, phone · licence: MIT · released 2012 · active

- **What it does:** A very fast spelling-correction and fuzzy-search algorithm that precomputes deletions of dictionary words; ports exist in many languages.
- **Good at:** Orders of magnitude faster than classic edit-distance lookups; used inside search engines and ASR post-processing.
- **Weak at:** No sentence context; needs a frequency dictionary.
- **What people say:** Users use SymSpell as the fast correction layer, including in an on-device Android keyboard and in a proofreading tool paired with an LLM. Its author pushed back on a rival's accuracy comparison, saying the edit-distance settings had not been raised from their defaults.
- **Links:** [Repo](https://github.com/wolfgarbe/SymSpell)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46221227) · [2](https://news.ycombinator.com/item?id=50487403) · [3](https://news.ycombinator.com/item?id=46910564) · [4](https://news.ycombinator.com/item?id=46915362)
- **Popularity:** 3,497 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “The Symmetric Delete spelling correction algorithm reduces the complexity of edit candidate generation and dictionary lookup for a given Damerau-Levenshtein distance.” [source](https://github.com/wolfgarbe/SymSpell)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Lookup provides a very fast spelling correction of single words.” [source](https://github.com/wolfgarbe/SymSpell)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46914198) · [2](https://github.com/wolfgarbe/SymSpell/issues/26)

### typos

**tool-app** · by crate-ci · n/a (Rust, curated misspelling lists) params · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 / MIT · released 2021 · active

- **What it does:** A fast source-code spell checker that matches against curated known-typo lists rather than dictionaries, so it rarely flags valid identifiers; used in CI and editors.
- **Good at:** Low false-positive rate on code, instant on large repos.
- **Weak at:** Only finds typos on its list; not a prose grammar checker.
- **What people say:** Posted twice on HN with brief positive reaction; widely adopted in Rust and CI workflows.
- **Links:** [Repo](https://github.com/crate-ci/typos)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27290276) · [2](https://news.ycombinator.com/item?id=33899438)
- **Popularity:** 4,239 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/crate-ci/typos/pull/1047) · [2](https://github.com/crate-ci/typos/issues/1090) · [3](https://github.com/crate-ci/typos/issues/956) · [4](https://github.com/crate-ci/typos/issues/865) · [5](https://github.com/crate-ci/typos/issues/1069)

### Vale

**tool-app** · by Joseph Kato (errata-ai) · needs about 50 MB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** An offline command-line prose linter that applies your own or published style guides (Microsoft, Google and others) through YAML rules, parsing Markdown, HTML and code comments, with editor and CI integration.
- **Good at:** House-style enforcement in docs-as-code and CI; deterministic and fast; ignores code blocks.
- **Weak at:** Ships no style opinions: you must configure and sync styles; not a grammar corrector; one-maintainer project.
- **Research note (no link, unverified):** The README notes it is led by a single developer seeking sponsorship.
- **Links:** [Repo](https://github.com/errata-ai/vale)
- **Popularity:** 6,465 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/vale-cli/vale/issues/10) · [2](https://github.com/vale-cli/vale/issues/778)

### CoEdIT (small, large, xl, xxl)

**neural-model** · by Grammarly · 77M (community small) / 0.78B / 2.9B / 11B params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-NC-4.0 (non-commercial); jbochi's coedit-small is Apache-2.0 · released 2023-05 · stale

- **What it does:** Instruction-tuned T5 editors that follow commands like 'fix grammar', 'make coherent' or 'paraphrase'; a quantised Candle build exists for CPU.
- **Good at:** Text editing instructions beyond grammar, small enough for a laptop.
- **Weak at:** Non-commercial licence on the official weights; not updated since 2024; English only.
- **Research note (no link, unverified):** Appears in editing-model comparisons.
- **Links:** [Hugging Face](https://huggingface.co/grammarly/coedit-large)
- **Popularity:** 163 Hugging Face likes · 2,530 recent downloads · licence on record: cc-by-nc-4.0

### GECToR

**neural-model** · by Grammarly (plus community ports) · 0.13B (RoBERTa-base) to 0.41B (DeBERTa-large) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · stale

- **What it does:** A sequence-tagging grammar corrector: instead of rewriting a sentence it predicts per-token edit tags and applies them iteratively, which is fast and non-autoregressive. HF ports include gotutiyan's RoBERTa and DeBERTa checkpoints and 2026 proofbird BERT models for English, French, Spanish, German and Italian.
- **Good at:** Fast, conservative edits you can inspect; English strong; permissive licence.
- **Weak at:** Upstream repo inactive since 2024; English-centred; old Python and transformers versions needed to reproduce; fewer fluency rewrites.
- **What people say:** The repo shows long-open issues and PRs and reports score differences with newer transformers; the 2026 multilingual proofbird ports show the approach is being revived outside Grammarly.
- **Links:** [Hugging Face](https://huggingface.co/gotutiyan/gector-roberta-base-5k) · [Repo](https://github.com/grammarly/gector)
- **Discussion:** [1](https://huggingface.co/proofbird/gector-bert-en)
- **Popularity:** 982 GitHub stars · 4,093 recent downloads · licence on record: Apache-2.0

### JamSpell

**classical-method** · by Filipp Ozinov (bakwc) · n/a (n-gram language model scoring) params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017 · stale

- **What it does:** A context-aware spell checker that ranks candidate corrections with a trigram language model, with Python, Java and Swig bindings.
- **Good at:** Uses surrounding words to choose among candidates; trains on your own corpus.
- **Weak at:** Last pushed 2024; model files are large; not neural.
- **What people say:** Users report pip installation failing on macOS Big Sur even with SWIG installed through Homebrew, and ask how to train it for a non-Latin language such as Hindi, including what to use in place of the English alphabet file.
- **Links:** [Repo](https://github.com/bakwc/JamSpell)
- **Discussion:** [1](https://stackoverflow.com/questions/68589256) · [2](https://stackoverflow.com/questions/65758602)
- **Popularity:** 666 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/bakwc/JamSpell/issues/133) · [2](https://github.com/bakwc/JamSpell/issues/65) · [3](https://github.com/bakwc/JamSpell/issues/24) · [4](https://github.com/bakwc/JamSpell/issues/53) · [5](https://github.com/bakwc/JamSpell/issues/6)

### Neuspell

**library** · by Sai Muralidhar Jayanthi and collaborators · BERT-base-class checkers params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020 · stale

- **What it does:** A neural spelling-correction toolkit combining several architectures (BERT, ELMo, CNN-LSTM) and training recipes for English.
- **Good at:** Research-grade comparison of neural spell checkers in one API.
- **Weak at:** Last pushed 2023; English only; heavy dependencies.
- **Research note (no link, unverified):** Mentioned in spell-checking surveys.
- **Links:** [Repo](https://github.com/neuspell/neuspell)
- **Popularity:** 717 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “NeuSpell is an open-source toolkit for context sensitive spelling correction in English.” [source](https://github.com/neuspell/neuspell)
- **Discussions that name it:** [1](https://github.com/neuspell/neuspell/issues/36) · [2](https://github.com/neuspell/neuspell/issues/77) · [3](https://github.com/neuspell/neuspell/issues/40) · [4](https://github.com/neuspell/neuspell/issues/95)

### nlprule

**library** · by Benjamin Minixhofer · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: MIT or Apache-2.0 (code); bundled binaries LGPL-2.1 from LanguageTool 5.2 · released 2020-12 · stale

- **What it does:** A Rust library with Python bindings that reimplements LanguageTool's rule-based grammar checking quickly for English and German, with experimental Spanish; also segmentation, POS tagging and lemmatisation.
- **Good at:** Much faster, lower-memory LanguageTool-style rule checks embeddable in a Rust or Python app.
- **Weak at:** Rules come from LanguageTool 5.2 (about 85% of English rules); spellchecking marked in-progress; Spanish experimental; no visible release activity.
- **Links:** [Repo](https://github.com/bminixhofer/nlprule)
- **Popularity:** 681 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A fast, low-resource Natural Language Processing and Error Correction library written in Rust. nlprule implements a rule- and lookup-based approach to NLP using resources from LanguageTool.” “A text processing pipeline doing sentence segmentation, part-of-speech tagging, lemmatization, chunking and disambiguation.” [source](https://github.com/bminixhofer/nlprule)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=37373890) · [2](https://news.ycombinator.com/item?id=32240870) · [3](https://github.com/bminixhofer/nlprule/issues/12) · [4](https://github.com/bminixhofer/nlprule/issues/45) · [5](https://github.com/bminixhofer/nlprule/pull/51)

### spelling-correction-english-base (and German, multilingual)

**neural-model** · by Oliver Guhr · 139M-248M params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (English and multilingual); Apache-2.0 (German) · released 2022-05 · stale

- **What it does:** Seq2seq spelling correctors trained on synthetic typos, with an ONNX build for English.
- **Good at:** Spelling mistakes in context, such as real-word errors.
- **Weak at:** Not updated since 2023; can paraphrase.
- **Research note (no link, unverified):** Modest downloads and likes.
- **Links:** [Hugging Face](https://huggingface.co/oliverguhr/spelling-correction-english-base)
- **Popularity:** 77 Hugging Face likes · 917 recent downloads · licence on record: mit

### T5 grammar correctors (vennify t5-base, Gramformer-style, visheratin efficient-mini/tiny)

**neural-model** · by community · 16M-223M params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: CC-BY-NC-SA-4.0 (vennify); MIT (visheratin) · released 2022 · superseded

- **What it does:** Fine-tuned T5 models that rewrite a sentence with grammar fixes; vennify's was the most downloaded grammar model on the Hub and has an ONNX/Xenova version.
- **Good at:** Tiny sizes (visheratin) and easy Transformers use.
- **Weak at:** Often rewrite more than needed; non-commercial licence on the popular one; stale.
- **What people say:** An HN commenter who had fine-tuned T5 grammar models asked about the open Grammit approach, showing T5 correctors are still a go-to hobbyist route.
- **Links:** [Hugging Face](https://huggingface.co/vennify/t5-base-grammar-correction)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45053553)
- **Popularity:** 187 Hugging Face likes · 331,981 recent downloads · licence on record: cc-by-nc-sa-4.0

## Where to watch

- Automattic/harper and languagetool-org releases
- proofbird, gotutiyan and Grammarly on the Hub (GECToR lineage)
- ai-forever/sage
- HN threads on local grammar checkers and browser AI APIs
