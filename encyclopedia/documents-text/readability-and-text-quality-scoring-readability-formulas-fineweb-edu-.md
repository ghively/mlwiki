# Readability and text-quality scoring (readability formulas, FineWeb-Edu-style quality classifiers)

*Family: [Documents & text](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-02*

Rate how hard a text is to read or how good or educational it is, with classic formulas, small regressors, or classifiers used to filter training data.

**Uses:** Check that user-facing text meets a reading-level target; Filter web crawls for LLM pretraining data; Rank or sample documents by educational value; Spot boilerplate, spam and low-quality lines before training

## State of play

Two separate worlds. For human readability, the classic formulas (Flesch, SMOG, Gunning Fog, Dale-Chall) live in small libraries such as textstat and TextDescriptives, with known caveats: they depend on syllable counting and sentence splitting, and some are statistically invalid on short text. A few small ML regressors now predict a grade level directly, but only for English. For data curation, the FineWeb-Edu approach (a small embedding model plus regression head trained on LLM labels) spawned many copies: NVIDIA's Nemotron-labelled version, QuRater, DeBERTa line-level and multilingual XLM-R variants, and very fast fastText filters from DCLM, Ultra-FineWeb and Dolma 3. Their limits are inherited taste: they favour text that resembles whatever the annotator LLM or seed set liked, and cap at 512-1024 tokens.

## What's still missing

No permissive, multilingual readability or CEFR-level scorer with published validation across many languages: the ML regressors are English-only and the formulas lack word lists for most languages. Quality classifiers have no agreed meaning of quality; each inherits its annotator's taste.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [agentlans deberta-v3-base-readability-v2](#agentlans-deberta-v3-base-readability-v2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [DataTrove](#datatrove) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [DCLM fastText classifier (OH-2.5 + ELI5)](#dclm-fasttext-classifier-oh-25--eli5) | neural-model | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [Dolma 3 fastText quality classifier](#dolma-3-fasttext-quality-classifier) | neural-model | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [FinerWeb quality classifier (line level)](#finerweb-quality-classifier-line-level) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [FineWeb-Edu classifier](#fineweb-edu-classifier) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [FineWeb2-HQ-Plus classifier](#fineweb2-hq-plus-classifier) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [KenLM perplexity filtering](#kenlm-perplexity-filtering) | classical-method | 2 GB | ≤16 GB | cpu | LGPL (GitHub shows no SPDX id) | maintained |
| [NeMo Curator FineWeb-Nemotron-4 edu classifier](#nemo-curator-fineweb-nemotron-4-edu-classifier) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | NVIDIA Open Model License (listed as other) | maintained |
| [NVIDIA quality-classifier-deberta](#nvidia-quality-classifier-deberta) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [QuRater-1.3B (QuRating)](#qurater-13b-qurating) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | not stated on the model card | maintained |
| [Textbook-quality fastText classifier v2](#textbook-quality-fasttext-classifier-v2) | neural-model | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [TextDescriptives](#textdescriptives) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [textstat](#textstat) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [Ultra-FineWeb classifier](#ultra-fineweb-classifier) | neural-model | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [py-readability-metrics](#py-readability-metrics) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |

## Entries

### agentlans deberta-v3-base-readability-v2

**neural-model** · by community (agentlans) · 0.18B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-10 · maintained

- **What it does:** DeBERTa-v3 regressor that predicts the US grade level needed to understand an English paragraph, trained on paragraphs from FineWeb-Edu, TinyStories, Wikipedia and arXiv abstracts. An XSmall version exists.
- **Good at:** A learned grade-level estimate that is less syllable-dependent than formulas.
- **Weak at:** English only; trained on 50-2,000 character paragraphs; the card warns it ignores subject familiarity and should not be the only basis for audience judgements.
- **Research note (no link, unverified):** Downloads are modest.
- **Links:** [Hugging Face](https://huggingface.co/agentlans/deberta-v3-base-readability-v2)
- **Family** (as declared on Hugging Face): fine-tuned from [DeBERTa-v3 (xsmall to large) and mDeBERTa-v3](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#deberta-v3-xsmall-to-large-and-mdeberta-v3)
- **Popularity:** 1 Hugging Face likes · 1,367 recent downloads · licence on record: apache-2.0

### DataTrove

**library** · by Hugging Face · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023-06 · active

- **What it does:** Pipeline library for filtering, deduplicating and processing text at scale on a local machine or a slurm cluster; includes a reproduction of the FineWeb pipeline and fastText-based statistics.
- **Good at:** The glue for running heuristic and classifier filters across big corpora; local multiprocessing works.
- **Weak at:** Infrastructure, not a scorer; the page does not itself list the individual filter names.
- **What people say:** A pull request switched all IO to fsspec so paths can be plain strings, tuples or DataFolder objects, with a note that memmap-dependent tokenization still needs a better solution for sources like S3.
- **Links:** [Repo](https://github.com/huggingface/datatrove)
- **Discussion:** [1](https://github.com/huggingface/datatrove/pull/49)
- **Popularity:** 3,444 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/huggingface/datatrove/issues/235) · [2](https://github.com/huggingface/datatrove/issues/238)

### DCLM fastText classifier (OH-2.5 + ELI5)

**neural-model** · by ML Foundations (DataComp-LM) · fastText (tiny) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024 · maintained

- **What it does:** fastText classifier separating instruction and ELI5-style high-quality text from raw Common Crawl; a percentile threshold on its score built the DCLM-Baseline dataset.
- **Good at:** Extremely cheap CPU filtering at web scale.
- **Weak at:** High quality here means looks like the seed data; the card gives no validation; threshold is your choice.
- **What people say:** Users ask how to pretrain on the DCLM data and want the pools from before the fastText filter so they can ablate the classifier. Reported problems include an ArrowConversionError during tokenization and failures running the eval script.
- **Links:** [Hugging Face](https://huggingface.co/mlfoundations/fasttext-oh-eli5) · [Repo](https://github.com/mlfoundations/dclm)
- **Discussion:** [1](https://github.com/mlfoundations/dclm/issues/68) · [2](https://github.com/mlfoundations/dclm/issues/20) · [3](https://github.com/mlfoundations/dclm/issues/22) · [4](https://github.com/mlfoundations/dclm/issues/59)
- **Popularity:** 1,486 GitHub stars · 31 Hugging Face likes · licence on record: mit
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50709964)

### Dolma 3 fastText quality classifier

**neural-model** · by Allen Institute for AI (Ai2) · fastText (tiny) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** High-versus-low quality fastText classifier from the Dolma 3 pipeline, trained with DCLM baseline, UltraChat and WildChat data.
- **Good at:** Another cheap, permissive CPU filter with a documented data pipeline.
- **Weak at:** Sparse card, no limitations stated.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/allenai/dolma3-fasttext-quality-classifier)
- **Popularity:** 4 Hugging Face likes · 134 recent downloads · licence on record: apache-2.0

### FinerWeb quality classifier (line level)

**neural-model** · by University of Turku (TurkuNLP) · 0.18B (DeBERTa-v3-base) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** Scores each line of text from 0 to 1 and labels it clean or a type of low-quality line, built for the FinerWeb-10BT dataset.
- **Good at:** Line-level removal of boilerplate and junk inside otherwise good pages.
- **Weak at:** English-centric; card warns about other languages and specialised domains.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/TurkuNLP/finerweb-quality-classifier)
- **Family** (as declared on Hugging Face): fine-tuned from [DeBERTa-v3 (xsmall to large) and mDeBERTa-v3](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#deberta-v3-xsmall-to-large-and-mdeberta-v3)
- **Popularity:** 4 Hugging Face likes · 63 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “This model is a DeBERTa-v3-base classifier trained to identify high and low-quality content in web text at the line level.” [source](https://huggingface.co/TurkuNLP/finerweb-quality-classifier)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model is specifically trained on English web text and may not perform well on other languages or specialized domains.” [source](https://huggingface.co/TurkuNLP/finerweb-quality-classifier)

### FineWeb-Edu classifier

**neural-model** · by Hugging Face (FineWeb team) · 0.11B (Snowflake Arctic-Embed-m with regression head) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-05 · maintained

- **What it does:** Rates how educational a web page is on a 0-5 scale; trained on about 450,000 FineWeb samples labelled by Llama 3 70B. A score of 3 or more was used to build the FineWeb-Edu dataset.
- **Good at:** The reference recipe for educational-value filtering; cheap enough to score billions of pages on CPU/GPU.
- **Weak at:** Card warns of drops outside FineWeb, bias toward academic-sounding text and primary- and grade-school-level focus; scores each page in isolation; context window is limited.
- **What people say:** Hugging Face threads ask about handling documents longer than the context limit, choosing classification versus regression, and requests to add a licence file.
- **Links:** [Hugging Face](https://huggingface.co/HuggingFaceFW/fineweb-edu-classifier)
- **Discussion:** [1](https://huggingface.co/HuggingFaceFW/fineweb-edu-classifier/discussions) · [2](https://huggingface.co/HuggingFaceFW/fineweb-edu-classifier/discussions/6)
- **Popularity:** 230 Hugging Face likes · 4,559 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “It is also focused on educational content relevant to primary and grade school levels and may not perform as well on content intended for higher education or specialized domains.” [source](https://huggingface.co/HuggingFaceFW/fineweb-edu-classifier)

### FineWeb2-HQ-Plus classifier

**neural-model** · by EPFL (epfml) · XLM-R base embeddings with small MLP head params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** One multilingual quality classifier for 101 languages used to filter FineWeb2-HQ-Plus; successor to per-language FineWeb2-HQ classifiers with instruction data and lower-resource upsampling.
- **Good at:** Single model for many languages.
- **Weak at:** Size and thresholds are not stated on the card.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/epfml/FineWeb2-HQ-Plus-Classifier)
- **Popularity:** 1 Hugging Face likes · licence on record: apache-2.0

### KenLM perplexity filtering

**classical-method** · by community (Kenneth Heafield) · n-gram language model params · needs about 2 GB of memory (estimate) · runs on cpu · licence: LGPL (GitHub shows no SPDX id) · released 2011-11 · maintained

- **What it does:** Fast n-gram language models; scoring documents by perplexity under a Wikipedia-trained model is the classic CCNet-style quality filter, and MUSS also used KenLM to filter mined paraphrases.
- **Good at:** No GPU, very fast, interpretable.
- **Weak at:** Rewards text that looks like the training corpus; blind to meaning and facts. This entry is based on repo metadata and the MUSS README, with no dedicated KenLM source read.
- **What people say:** Users report trouble installing KenLM, including build failures on macOS and with Python wheels, an ImportError after setup.py install, and a memory error when a C++ example exits.
- **Links:** [Repo](https://github.com/kpu/kenlm)
- **Discussion:** [1](https://github.com/kpu/kenlm/issues/35) · [2](https://github.com/kpu/kenlm/issues/421) · [3](https://github.com/kpu/kenlm/issues/107) · [4](https://github.com/kpu/kenlm/issues/430) · [5](https://github.com/kpu/kenlm/issues/186) · [6](https://github.com/kpu/kenlm/issues/177)
- **Popularity:** 2,826 GitHub stars

### NeMo Curator FineWeb-Nemotron-4 edu classifier

**neural-model** · by NVIDIA · 0.11B (Arctic-Embed-m based) params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: NVIDIA Open Model License (listed as other) · released 2025-02 · maintained

- **What it does:** The same recipe as FineWeb-Edu but with labels from Nemotron-4-340B-Instruct on a similar FineWeb subset; used as one member of the ensemble that built Nemotron-CC.
- **Good at:** A differently-labelled second opinion for ensembles inside NeMo Curator.
- **Weak at:** Custom NVIDIA licence; the card is inconsistent about the annotator model version.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/nemocurator-fineweb-nemotron-4-edu-classifier) · [Repo](https://github.com/NVIDIA-NeMo/Curator)
- **Popularity:** 1,882 GitHub stars · 14 Hugging Face likes · 5,110 recent downloads · licence on record: other

### NVIDIA quality-classifier-deberta

**neural-model** · by NVIDIA · 0.18B (DeBERTa-v3-base, 1024-token context) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2024-08 · maintained

- **What it does:** Labels documents High, Medium or Low quality, trained on about 23,000 human-annotated Common Crawl samples judged on accuracy, clarity, coherence, grammar, depth and usefulness.
- **Good at:** Human-labelled (not LLM-labelled) quality annotations with a permissive licence.
- **Weak at:** The card admits it is poor at recognising the High class, and that annotators disagree; no language list.
- **What people say:** One thread reports a DLL load error (fbgemm.dll) on Windows when running the example, which the reporter says was resolved with a PyTorch forum fix.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/quality-classifier-deberta)
- **Discussion:** [1](https://huggingface.co/nvidia/quality-classifier-deberta/discussions/2)
- **Popularity:** 78 Hugging Face likes · 4,970 recent downloads · licence on record: apache-2.0

### QuRater-1.3B (QuRating)

**neural-model** · by Princeton NLP · 1.3B (Sheared-LLaMA) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: not stated on the model card · released 2024-02 · maintained

- **What it does:** Outputs four logits for writing style, required expertise, facts and trivia, and educational value, from pairwise GPT-3.5 judgments; for long documents you average 512-token windows.
- **Good at:** Rates several quality criteria separately, so you can mix them.
- **Weak at:** 512-token training length; no licence stated; heavier than 0.1B classifiers.
- **What people say:** One user wanted to use the trained QuRater model to select and sample a fraction of a dataset, a use case the repo did not cover.
- **Links:** [Hugging Face](https://huggingface.co/princeton-nlp/QuRater-1.3B) · [Repo](https://github.com/princeton-nlp/QuRating) · [Paper](https://arxiv.org/abs/2402.09739)
- **Discussion:** [1](https://github.com/princeton-nlp/QuRating/issues/4)
- **Popularity:** 203 GitHub stars · 20 Hugging Face likes · 9,683 recent downloads
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Note: The model was only fine-tuned on sequences of up to 512 tokens, and should not be used for longer documents.” “Note that the quality ratings do not measure the social or literary value of a text and should *not* be used for textual or demographic studies.” [source](https://huggingface.co/princeton-nlp/QuRater-1.3B)

### Textbook-quality fastText classifier v2

**neural-model** · by community (kenhktsui) · fastText (tiny) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2024-05 · maintained

- **What it does:** Scores English text as High, Mid or Low textbook-like quality (0-2 score), inspired by the Textbooks Are All You Need idea; the card says it processes over 2,000 examples a second on CPU.
- **Good at:** Fast on-the-fly filtering.
- **Weak at:** Downstream validation is thin on the card and the author flags it as not tested on instruction data.
- **What people say:** One thread reports very low scores for short sentences while long repeated text scores high, and a maintainer asks for examples and suggests document length may correlate with score. Other questions ask for a quantized .ftz build, which a reply says was released, and whether Chinese text is supported, which a maintainer says is planned but not yet available.
- **Links:** [Hugging Face](https://huggingface.co/kenhktsui/llm-data-textbook-quality-fasttext-classifier-v2)
- **Discussion:** [1](https://huggingface.co/kenhktsui/llm-data-textbook-quality-fasttext-classifier-v2/discussions/3) · [2](https://huggingface.co/kenhktsui/llm-data-textbook-quality-fasttext-classifier-v2/discussions/1) · [3](https://huggingface.co/kenhktsui/llm-data-textbook-quality-fasttext-classifier-v2/discussions/2)
- **Popularity:** 29 Hugging Face likes · 1,473 recent downloads · licence on record: mit

### TextDescriptives

**library** · by community (HLasse, Aarhus University) · n/a (spaCy pipeline components) params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-01 · maintained

- **What it does:** spaCy components that compute readability scores (Flesch, SMOG, Fog, ARI, Coleman-Liau, LIX, RIX), dependency distance, POS proportions, sentence coherence, information-theory metrics and Gopher-style quality heuristics such as duplicate fractions and symbol-to-word ratio.
- **Good at:** Many descriptive features in one pipeline pass, and a pass/fail quality check for corpus filtering.
- **Weak at:** Language coverage depends on available spaCy models; heavier than textstat.
- **What people say:** A GitHub issue asks for a browser-based demo, arguing that the popularity of Coh-Metrix came partly from being usable without programming. A pull request adds an out-of-vocabulary ratio to the quality component.
- **Links:** [Repo](https://github.com/HLasse/TextDescriptives)
- **Discussion:** [1](https://github.com/HLasse/TextDescriptives/issues/212) · [2](https://github.com/HLasse/TextDescriptives/pull/164)
- **Popularity:** 369 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A Python library for calculating a large variety of metrics from text(s) using spaCy v.3 pipeline components and extensions.” “TextDescriptives includes convenience functions for extracting metrics from a Doc to a Pandas DataFrame or a dictionary.” [source](https://github.com/HLasse/TextDescriptives)

### textstat

**library** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014-06 · maintained

- **What it does:** Python package computing Flesch Reading Ease, Flesch-Kincaid Grade, Gunning Fog, SMOG, ARI, Coleman-Liau, Linsear Write, Dale-Chall, Spache and a consensus grade, plus language variants (Spanish, Italian, Arabic, German) and counts of syllables, words and sentences.
- **Good at:** The default quick readability check; works offline with Pyphen and CMU dictionary syllables.
- **Weak at:** Syllable counting and sentence splitting are approximate; SMOG needs at least 30 sentences to be valid; some formulas are unreliable on complex text; non-English coverage is partial.
- **What people say:** The open issues are mostly requests for more languages (Japanese, Dutch, Spanish word lists), for more formulas, better sentence segmentation, a sentence-count accuracy complaint and a crash on empty strings.
- **Links:** [Repo](https://github.com/textstat/textstat)
- **Discussion:** [1](https://github.com/textstat/textstat/issues)
- **Popularity:** 1,395 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Textstat is an easy to use library to calculate statistics from text.” [source](https://github.com/textstat/textstat)
- **Discussions that name it:** [1](https://github.com/textstat/textstat/issues/77) · [2](https://github.com/textstat/textstat/issues/94) · [3](https://github.com/textstat/textstat/issues/118)

### Ultra-FineWeb classifier

**neural-model** · by OpenBMB · fastText (tiny) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-06 · maintained

- **What it does:** Bilingual (English and Chinese) fastText quality classifier whose seed samples were chosen by a low-cost verification pipeline measuring effect on LLM training; produced the Ultra-FineWeb dataset.
- **Good at:** CPU-fast filtering with separate English and Chinese weights.
- **Weak at:** Only two languages; the dataset licences it was built from still apply.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/openbmb/Ultra-FineWeb-classifier)
- **Popularity:** 56 Hugging Face likes · 283 recent downloads · licence on record: apache-2.0

### py-readability-metrics

**library** · by community (cdimascio) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-01 · stale

- **What it does:** Python readability formulas (Flesch, Flesch-Kincaid, Gunning Fog, Coleman-Liau, Dale-Chall, ARI, SMOG, Spache, Linsear Write) behind a simple object API. Based on the repo description; README not read.
- **Good at:** Small and simple.
- **Weak at:** Last commit in 2024; English only.
- **What people say:** One Stack Overflow question reports a name collision when py-readability-metrics and readability-lxml are installed together, because both provide a module named readability and the second import overrides the first.
- **Links:** [Repo](https://github.com/cdimascio/py-readability-metrics)
- **Discussion:** [1](https://stackoverflow.com/questions/77719871)
- **Popularity:** 410 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=21190755) · [2](https://github.com/cdimascio/py-readability-metrics/issues/17) · [3](https://github.com/cdimascio/py-readability-metrics/issues/4)

## Where to watch

- huggingface.co/HuggingFaceFW and huggingface.co/HuggingFaceTB
- NVIDIA NeMo Curator releases
- huggingface.co/epfml (multilingual quality filters)
- github.com/textstat/textstat/issues
