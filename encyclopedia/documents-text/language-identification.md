# Language identification

*Family: [Documents & text](README.md) · 14 entries · maturity: mature · researched 2026-12-02*

Detects which natural language (and sometimes script) a piece of text is written in.

**Uses:** Routing text to the right translation or NLP model; Filtering web corpora by language; Search and indexing; Moderation pipelines; Detecting mixed-language or code-switched text; Browser and mail client language hints

## State of play

The workhorses are tiny n-gram and fastText models: fastText lid.176 and the NLLB-era LID-218, CLD2, CLD3, langid.py, and Lingua. Since 2023 the coverage frontier moved to GlotLID (about 2,000 labels, fastText) and the HPLT OpenLID line (v3 in 2026, GPL-3.0), and in 2026 compact transformer classifiers (Horizon-Labs on mmBERT, papluca on XLM-R) appeared. No tool dominates: a 2026 CommonLID evaluation on messy web data found GlotLID strongest on coverage but slower, CLD2 fast and competitive on its limited set, and general LLMs not beating specialised detectors; it also found Bible-register bias and Arabic-dialect label conflicts. Practical rules from threads: n-gram models struggle on short text and mixed-language text, restrict the candidate language list when you can, and trigram libraries do worse on very short strings than Lingua. Licences matter: fastText LID-218 is non-commercial, OpenLID is GPL-3.0, GlotLID is Apache-2.0 but its training sources vary. Open problems are closely related varieties, code-switching, romanised text and low-resource languages.

## What's still missing

Short-text and code-switched identification is still weak, romanised text is largely unsupported, close varieties (Arabic dialects, Serbo-Croatian) lack consistent labels, and there is no widely agreed permissively licensed model with both GlotLID-scale coverage and CLD2-scale speed.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [FastSpell](#fastspell) | library | 0.2 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [fastText LID-218 (lid218e from NLLB)](#fasttext-lid-218-lid218e-from-nllb) | neural-model | 1.2 GB | ≤16 GB | cpu | CC-BY-NC-4.0 (non-commercial) | maintained |
| [GlotLID (v4)](#glotlid-v4) | neural-model | 0.1 GB | ≤16 GB | cpu, mcu, browser | Apache-2.0 plus notices (Hub lists licence as 'other: apache-2.0-plus-notices'; check training-data licences) | active |
| [Horizon-Labs language-detection-small](#horizon-labs-language-detection-small) | neural-model | 0.3 GB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [langdetect](#langdetect) | library | 50 MB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [langid.py and py3langid](#langidpy-and-py3langid) | library | 50 MB | ≤16 GB | cpu | BSD (langid.py); BSD-3-Clause (py3langid) | maintained |
| [Lingua (lingua-py, lingua-rs, lingua-go)](#lingua-lingua-py-lingua-rs-lingua-go) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [OpenLID-v3](#openlid-v3) | neural-model | ? | ? | cpu, mcu, browser | GPL-3.0 | active |
| [Polyglot Tagger (token-level language ID)](#polyglot-tagger-token-level-language-id) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [Small embeddable detectors (ELD, whichlang, whatlang-rs, TinyLD)](#small-embeddable-detectors-eld-whichlang-whatlang-rs-tinyld) | library | 30 MB | ≤16 GB | cpu, browser, phone | Apache-2.0 (ELD); others permissive, check each repo | active |
| [xlm-roberta-base-language-detection](#xlm-roberta-base-language-detection) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, browser | MIT | maintained |
| [CLD2 and pycld2](#cld2-and-pycld2) | library | 50 MB | ≤16 GB | cpu, mcu, phone, browser | Apache-2.0 | stale |
| [CLD3](#cld3) | neural-model | 50 MB | ≤16 GB | cpu, phone, browser | Apache-2.0 | stale |
| [fastText lid.176](#fasttext-lid176) | neural-model | 0.13 GB | ≤16 GB | cpu, mcu, phone, browser | CC-BY-SA-3.0 | stale |

## Entries

### FastSpell

**library** · by Prompsit / Bitextor · n/a (fastText plus Hunspell) params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released unknown · maintained

- **What it does:** A targeted language identifier: fastText predicts the language, and Hunspell dictionaries are used to tell apart closely related languages (for example Spanish versus Galician) when the target is known. Aggressive and conservative modes trade recall for 'unk'.
- **Good at:** Separating closely related languages in corpus cleaning for a known target language.
- **Weak at:** Needs Hunspell dictionaries per language and a downloaded fastText model; install problems with cyhunspell on some Python versions; GPL-3.0; still mislabels some sentences.
- **What people say:** The maintainers tune FastSpell for similar-language pairs, such as Tigrinya versus Amharic, by reviewing HPLT data in rounds.
- **Links:** [Repo](https://github.com/mbanon/fastspell)
- **Discussion:** [1](https://github.com/mbanon/fastspell/issues/22)
- **Popularity:** 38 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “FastSpell will try to determine the language of a sentence by using FastText.” [source](https://github.com/mbanon/fastspell)
- **Discussions that name it:** [1](https://github.com/mbanon/fastspell/pull/17) · [2](https://github.com/mbanon/fastspell/issues/23) · [3](https://github.com/mbanon/fastspell/pull/6) · [4](https://github.com/mbanon/fastspell/issues/26)

### fastText LID-218 (lid218e from NLLB)

**neural-model** · by Meta AI · fastText (about 1.2 GB model.bin) params · needs about 1.2 GB of memory (estimate) · runs on cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2022-07 · maintained

- **What it does:** The language-ID model released with NLLB, detecting 217 languages.
- **Good at:** Broad coverage and a long track record.
- **Weak at:** Non-commercial licence; numpy 2 incompatibility with the fastText Python package; biased word vectors noted on the card.
- **What people say:** Hub threads are about licence confusion (the NLLB release is CC-BY-NC while the original fastText models are CC-BY-SA), the numpy incompatibility, and finding the full label list.
- **Links:** [Hugging Face](https://huggingface.co/facebook/fasttext-language-identification)
- **Discussion:** [1](https://huggingface.co/facebook/fasttext-language-identification/discussions/4) · [2](https://huggingface.co/facebook/fasttext-language-identification/discussions/9) · [3](https://huggingface.co/facebook/fasttext-language-identification/discussions/2)
- **Popularity:** 288 Hugging Face likes · 334,243 recent downloads · licence on record: cc-by-nc-4.0

### GlotLID (v4)

**neural-model** · by CIS, LMU Munich · fastText, 96-dim n-grams (model.bin 783 MB; quantised .ftz 101 MB; small .ftz 35 MB) params · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, browser · licence: Apache-2.0 plus notices (Hub lists licence as 'other: apache-2.0-plus-notices'; check training-data licences) · released 2023-10 (v4 in 2026) · active

- **What it does:** A fastText classifier with about 2,060 language-script labels, built to cover low-resource languages; the maintainers recommend fasttext-turbo for about triple speed, and community GGUF and ONNX ports exist.
- **Good at:** Widest coverage of any open detector; strong on low-resource languages and corpus filtering.
- **Weak at:** Slower than CLD2; small model is less accurate between close relatives; can favour religious register on web data; some training sources are restrictively licensed.
- **What people say:** The 2026 CommonLID paper found it among the strongest overall for coverage and accuracy but much slower, with a reported lean towards religious text on web pages; it also noted zero-shot GPT models underperformed it.
- **Links:** [Hugging Face](https://huggingface.co/cis-lmu/glotlid) · [Paper](https://arxiv.org/pdf/2310.16248)
- **Discussion:** [1](https://arxiv.org/html/2601.18026v2) · [2](https://huggingface.co/cis-lmu/glotlid/discussions/1)
- **Popularity:** 112 Hugging Face likes · 468,877 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “GlotLID is a Fasttext language identification (LID) model that supports more than 2000 labels.” [source](https://huggingface.co/cis-lmu/glotlid)

### Horizon-Labs language-detection-small

**neural-model** · by Horizon-Labs · 141M (mmBERT-small, 269 MB int8 ONNX) params · needs about 0.3 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** A 183-language classifier using FLORES-200 codes, trained on openly licensed web text, with browser-ready ONNX.
- **Good at:** Apache licence with broad coverage; the card says it beats fastText models on sentences and short prefixes in its own tests.
- **Weak at:** Close varieties (Bosnian/Croatian) confused; Arabic dialects merged; Cantonese unsupported; one label for mixed text; self-reported benchmarks.
- **Research note (no link, unverified):** Too new for community threads; the card concedes GlotLID still wins on several languages.
- **Links:** [Hugging Face](https://huggingface.co/Horizon-Labs/language-detection-small)
- **Family** (as declared on Hugging Face): quantized from [jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- **Popularity:** 232 recent downloads · licence on record: apache-2.0

### langdetect

**library** · by Mimino666 (port of Shuyo Nakatani's detector) · n/a (Naive Bayes; 55 languages) params · needs about 50 MB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2014 · maintained

- **What it does:** A Python port of Google's older language-detection library; results can vary between runs unless you fix the seed.
- **Good at:** Ubiquitous and easy; narrow sets work well.
- **Weak at:** Non-deterministic by default; limited languages; slow in pure Python.
- **What people say:** A 2026 comparison paper includes it among narrow detectors that improve markedly when restricted to supported languages.
- **Links:** [Repo](https://github.com/Mimino666/langdetect)
- **Discussion:** [1](https://arxiv.org/html/2601.18026v2)
- **Popularity:** 1,905 GitHub stars
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Language detection algorithm is non-deterministic, which means that if you try to run it on a text which is either too short or too ambiguous, you might get different results everytime you run it.” [source](https://github.com/Mimino666/langdetect)
- **Discussions that name it:** [1](https://github.com/Mimino666/langdetect/issues/51) · [2](https://news.ycombinator.com/item?id=35207970) · [3](https://news.ycombinator.com/item?id=45922990) · [4](https://news.ycombinator.com/item?id=46931615)

### langid.py and py3langid

**library** · by Marco Lui and Timothy Baldwin; py3langid fork · n/a (Naive Bayes; 97 languages, py3langid 0.4 retrained for 139) params · needs about 50 MB of memory (estimate) · runs on cpu · licence: BSD (langid.py); BSD-3-Clause (py3langid) · released 2011 · maintained

- **What it does:** A standalone, domain-robust language identifier; py3langid is a faster modernised fork with a web service mode.
- **Good at:** Robust to markup and domain; simple pip install.
- **Weak at:** Original repo untouched since about 2020; old 97-language coverage.
- **What people say:** Users report that short or name-heavy inputs get misclassified, such as a short English phrase tagged as German and an English sentence tagged as Latin because of a Latin-looking name. Early python3 support and pip install problems came up, and one contributor shared a patch that sped up line-mode classification considerably. One researcher called it awesome and offered training data to extend the language set.
- **Links:** [Repo](https://github.com/saffsd/langid.py) · [Home](https://pypi.org/project/py3langid)
- **Discussion:** [1](https://github.com/saffsd/langid.py/issues/24) · [2](https://github.com/saffsd/langid.py/issues/40) · [3](https://github.com/saffsd/langid.py/issues/28) · [4](https://github.com/saffsd/langid.py/issues/11) · [5](https://github.com/saffsd/langid.py/issues/22)
- **Popularity:** 2,463 GitHub stars
- **Discussions that name it:** [1](https://github.com/saffsd/langid.py/issues/27)

### Lingua (lingua-py, lingua-rs, lingua-go)

**library** · by Peter M. Stahl · n/a (n-gram models with rules; 75 languages) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020 · active

- **What it does:** A rule filter by alphabet and unique letters, then a Naive-Bayes n-gram model (sizes 1-5) tuned for short phrases and single words; has a low-accuracy mode and experimental mixed-language detection.
- **Good at:** Short text and single words; available for Python, Rust, Go and Kotlin.
- **Weak at:** Only 75 languages; high-accuracy mode slower than CLD2; mixed-language detection is experimental; Python 3.12+ needed for lingua-py.
- **What people say:** In the HN thread for lingua-go, users liked the clear README, one tried it for guessing a book's language from its title because trigram libraries got it wrong, and another warned character n-grams struggle with mixed-language, short or unknown-language text.
- **Links:** [Repo](https://github.com/pemistahl/lingua-py)
- **Discussion:** [1](https://news.ycombinator.com/item?id=30309534)
- **Popularity:** 1,824 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/pemistahl/lingua-py/issues/239) · [2](https://github.com/pemistahl/lingua-py/issues/155) · [3](https://github.com/pemistahl/lingua-py/issues/209)

### OpenLID-v3

**neural-model** · by HPLT project (University of Oslo and partners) · fastText, 256-dim character n-grams params · memory need unknown · runs on cpu, mcu, browser · licence: GPL-3.0 · released 2026-02 · active

- **What it does:** A fastText detector for about 194-299 language varieties (the card is inconsistent) trained on openly licensed data, with a precision focus on closely related languages; v3 improves on v2.
- **Good at:** Open data lineage; precise on closely related languages; ensembling with GlotLID raises precision.
- **Weak at:** GPL-3.0 limits embedding; needs fasttext 0.9.3 and NumPy below 2.0; Arabic dialects may only resolve to macrolanguage.
- **What people say:** The OpenLID-v3 experience report says top-1 ensembling with GlotLID gives the best precision; no forum threads found.
- **Links:** [Hugging Face](https://huggingface.co/HPLT/OpenLID-v3) · [Paper](https://arxiv.org/pdf/2602.13139)
- **Discussion:** [1](https://arxiv.org/html/2601.18026v2)
- **Popularity:** 8 Hugging Face likes · 1,819 recent downloads · licence on record: gpl-3.0

### Polyglot Tagger (token-level language ID)

**neural-model** · by polyglot-tagger · 0.28B (XLM-RoBERTa-base token tagger) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2026-04 · active

- **What it does:** Predicts BIO language tags per token for about 100 languages, aimed at code-switched and mixed-language documents; marked experimental.
- **Good at:** Mixed-language text where a single label is wrong.
- **Weak at:** Confuses close pairs (Danish/Norwegian, Spanish/Portuguese); short text and romanised text are weak; experimental.
- **Research note (no link, unverified):** No community threads; research on token-level detection (MixLID, MaskLID) frames the problem as unsolved.
- **Links:** [Hugging Face](https://huggingface.co/polyglot-tagger/language-identification) · [Paper](https://arxiv.org/pdf/2406.06263)
- **Family** (as declared on Hugging Face): fine-tuned from [XLM-RoBERTa (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#xlm-roberta-base-large)
- **Popularity:** 122 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model is trained on a sentence with a minimum of four tokens, so it may not accurately classify very short and ambigous statements.” [source](https://huggingface.co/polyglot-tagger/language-identification)

### Small embeddable detectors (ELD, whichlang, whatlang-rs, TinyLD)

**library** · by community · n/a (n-gram tables; ELD 60 languages, tens of MB) params · needs about 30 MB of memory (estimate) · runs on cpu, browser, phone · licence: Apache-2.0 (ELD); others permissive, check each repo · released 2021-2026 · active

- **What it does:** Speed-focused detectors in C (ELD, over a million lines per second single-threaded by the author's claim), Rust (whichlang from Quickwit, whatlang-rs) and Node (TinyLD).
- **Good at:** Embedding into search engines and edge services at very low cost.
- **Weak at:** Few languages; ELD reads only the first 1,000 bytes; self-reported benchmarks.
- **What people say:** In the ELD Show HN thread, commenters asked how n-gram scores are weighted and why no training code was supplied; whichlang and whatlang were announced on HN with little discussion.
- **Links:** [Repo](https://github.com/nitotm/eldc) · [Home](https://quickwit.io/blog/whichlang-language-detection-library/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48538745) · [2](https://news.ycombinator.com/item?id=35999558)
- **Popularity:** 9 GitHub stars · licence on record: Apache-2.0

### xlm-roberta-base-language-detection

**neural-model** · by papluca · 0.28B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT · released 2022-03 · maintained

- **What it does:** XLM-RoBERTa fine-tuned on the Language Identification dataset for 20 languages, with ONNX and OpenVINO ports.
- **Good at:** Strong within its 20 languages, easy to run in Transformers.
- **Weak at:** Only 20 languages; much heavier than fastText for the same job; no guidance on short text.
- **Research note (no link, unverified):** Over 100k monthly downloads; used wherever a Transformers-native detector is wanted, though its fixed language set is the usual complaint.
- **Links:** [Hugging Face](https://huggingface.co/papluca/xlm-roberta-base-language-detection)
- **Family** (as declared on Hugging Face): fine-tuned from [XLM-RoBERTa (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#xlm-roberta-base-large)
- **Popularity:** 377 Hugging Face likes · 109,093 recent downloads · licence on record: mit

### CLD2 and pycld2

**library** · by Google (Chromium) · n/a (naive Bayes on n-grams; 80+ languages, up to 160+ in the full build) params · needs about 50 MB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: Apache-2.0 · released 2013 · stale

- **What it does:** The compact language detector inside Chromium, usable on plain text or HTML, with a reliability score; pycld2 is the Python binding and Common Crawl built on it.
- **Good at:** Very fast, tiny, good on clean web text for its supported languages.
- **Weak at:** Frozen since about 2021; fewer languages than GlotLID; poor on short text.
- **What people say:** The CommonLID paper found CLD2 competitive and fast on its supported set, sometimes beating GlotLID; the ELD author benchmarks against it.
- **Links:** [Repo](https://github.com/CLD2Owners/cld2) · [Home](https://pypi.python.org/pypi/pycld2/0.31)
- **Discussion:** [1](https://arxiv.org/html/2601.18026v2) · [2](https://news.ycombinator.com/item?id=48538745)
- **Popularity:** 906 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CLD2 is a Naïve Bayesian classifier, using one of three different token algorithms.” [source](https://github.com/CLD2Owners/cld2)
- **When to use it, from the project's page** (picked by a model, not rewritten): “CLD2 probabilistically detects over 80 languages in Unicode UTF-8 text, either plain text or HTML/XML.” “For mixed-language input, CLD2 returns the top three languages found and their approximate percentages of the total text bytes (e.g. 80% English and 20% French out of 1000 bytes of text means about 800 bytes of English and 200 bytes of French).” [source](https://github.com/CLD2Owners/cld2)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The design target is web pages of at least 200 characters (about two sentences); CLD2 is not designed to do well on very short text, lists of proper names, part numbers, etc.” [source](https://github.com/CLD2Owners/cld2)
- **Discussions that name it:** [1](https://github.com/CLD2Owners/cld2/issues/29) · [2](https://github.com/CLD2Owners/cld2/issues/11) · [3](https://github.com/CLD2Owners/cld2/issues/24) · [4](https://github.com/CLD2Owners/cld2/pull/52) · [5](https://github.com/CLD2Owners/cld2/issues/35)

### CLD3

**neural-model** · by Google · tiny neural net over character n-grams params · needs about 50 MB of memory (estimate) · runs on cpu, phone, browser · licence: Apache-2.0 · released 2016 · stale

- **What it does:** Chromium's neural successor to CLD2 with about 100 language and script labels; the GitHub repo is archived.
- **Good at:** Small, embeddable, narrow language sets.
- **Weak at:** Archived; accuracy drops on broad multi-domain data unless you restrict languages.
- **What people say:** A 2026 comparison notes narrow models like CLD3 and langdetect improve dramatically when unsupported languages are excluded.
- **Links:** [Repo](https://github.com/google/cld3)
- **Discussion:** [1](https://arxiv.org/html/2601.18026v2)
- **Popularity:** 886 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CLD3 is a neural network model for language identification.” [source](https://github.com/google/cld3)

### fastText lid.176

**neural-model** · by Facebook AI Research · fastText (126 MB bin or about 1 MB ftz) params · needs about 0.13 GB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: CC-BY-SA-3.0 · released 2017 · stale

- **What it does:** A 176-language detector, still the default 'fast and decent' choice, with a tiny quantised variant.
- **Good at:** Speed and size; huge installed base.
- **Weak at:** Short texts; fastText is archived upstream; limited label set vs newer models.
- **What people say:** Its launch thread on HN was warm, a commenter compared it against Google's CLD, and the Tatoeba data lineage was pointed out; later benchmarks note weaker accuracy on short text.
- **Links:** [Repo](https://github.com/facebookresearch/fastText) · [Home](https://fasttext.cc/blog/2017/10/02/blog-post.html)
- **Discussion:** [1](https://news.ycombinator.com/item?id=15393518)
- **Popularity:** 26,494 GitHub stars · licence on record: MIT

## Where to watch

- cisnlp (GlotLID) and HPLT (OpenLID) releases
- CommonLID and other language-ID benchmark papers
- Horizon-Labs on the Hub
- Lingua and ELD repos
- papers on code-switching identification (MaskLID, MixLID)
