# Authorship attribution and stylometry

*Family: [Documents & text](README.md) · 9 entries · maturity: mature · researched 2026-12-02*

Determines who wrote a text, or whether two texts share an author, from writing-style features rather than content.

**Uses:** Literary and historical disputed-authorship studies; Forensic comparison of documents; Plagiarism and ghost-writing checks; Style similarity search

## State of play

Classical stylometry (Burrows Delta, character n-gram classifiers, function-word frequencies) remains the core of the digital-humanities toolkit through R's stylo, JGAAP and the small Python library faststylometry. Neural approaches learn style embeddings: LUAR (Apache-2.0, trained on Reddit, Amazon and Reddit-like authorship tasks) and the content-controlled Style-Embedding model are the commonly used Hub models. PAN shared tasks provide baselines and evaluation code. Open problems include topic leakage, short texts, and telling machine-written from human text, which is a separate detection task.

## What's still missing

Open small models for authorship across many languages are scarce; most neural checkpoints are English and Reddit-trained, and reliable verification on short texts remains unsolved.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Burrows Delta and character n-gram classifiers](#burrows-delta-and-character-n-gram-classifiers) | classical-method | 0.1 GB | ≤16 GB | cpu | n/a (method) | maintained |
| [Fast Stylometry](#fast-stylometry) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [JGAAP](#jgaap) | tool-app | 1 GB | ≤16 GB | cpu | AGPL-3.0 (free to use) | maintained |
| [LUAR (MUD / CRUD)](#luar-mud--crud) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [PAN shared-task baselines (pan-code)](#pan-shared-task-baselines-pan-code) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [Small authorship-verification fine-tunes (bert-authorship-verification, ModernBERT-base-authorship-verification)](#small-authorship-verification-fine-tunes-bert-authorship-verification-modernbert-base-authorship-verification) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT (swan07); unlisted (ModernBERT) | maintained |
| [Style-Embedding](#style-embedding) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | not stated on card | maintained |
| [stylo (R package)](#stylo-r-package) | library | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [stylometry (jpotts18)](#stylometry-jpotts18) | library | 0.1 GB | ≤16 GB | cpu | unknown | stale |

## Entries

### Burrows Delta and character n-gram classifiers

**classical-method** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: n/a (method) · released 2002 · maintained

- **What it does:** Compare relative frequencies of the most common words or character n-grams between texts and classify with distance measures or linear SVMs.
- **Good at:** Long texts, small corpora, interpretable results.
- **Weak at:** Topic confounds and short texts.
- **Research note (no link, unverified):** Stylo and faststylometry both build on this family.
- **Links:** [Home](https://cran.r-project.org/package=stylo)

### Fast Stylometry

**library** · by Fast Data Science · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021 · maintained

- **What it does:** Python implementation of Burrows Delta with corpus loaders, a pandas output and probability calibration for same-author likelihood.
- **Good at:** Quick Delta experiments in Python.
- **Weak at:** README documents a NumPy 2 build problem; small project.
- **What people say:** A user reported that the examples in the repository did not run. Another reported a traceback when calling calculate_burrows_delta under Python 3.7.
- **Links:** [Repo](https://github.com/fastdatascience/faststylometry)
- **Discussion:** [1](https://github.com/fastdatascience/faststylometry/issues/2) · [2](https://github.com/fastdatascience/faststylometry/issues/1)
- **Popularity:** 55 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Fast Stylometry is a Python library for calculating the Burrows' Delta.” “Burrows' Delta is an algorithm for comparing the similarity of the writing styles of documents, known as forensic stylometry.” [source](https://github.com/fastdatascience/faststylometry)

### JGAAP

**tool-app** · by EVL Lab, Duquesne University · needs about 1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 (free to use) · released 2006 · maintained

- **What it does:** Java GUI for authorship attribution that packages many feature extractors and classifiers for non-experts, with an experiment engine for large runs.
- **Good at:** Point-and-click experiments without coding.
- **Weak at:** Java and Eclipse-era build; AGPL; limited documentation on the page.
- **What people say:** JGAAP is praised as a GUI that lets non-experts apply stylometry methods, and it also offers a Java API. It was used in a 2013 authorship analysis of a pseudonymous novel, and one macOS user struggled to let it open files in Documents.
- **Links:** [Repo](https://github.com/evllabs/JGAAP)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9718832) · [2](https://news.ycombinator.com/item?id=9718812) · [3](https://news.ycombinator.com/item?id=6052918) · [4](https://github.com/evllabs/JGAAP/issues/117)
- **Popularity:** 288 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “JGAAP is a tool to allow nonexperts to use cutting edge machine learning techniques on text attribution problems.” [source](https://github.com/evllabs/JGAAP)
- **Discussions that name it:** [1](https://github.com/evllabs/JGAAP/issues/118)

### LUAR (MUD / CRUD)

**neural-model** · by Rafael Rivera Soto et al. (Johns Hopkins) · RoBERTa-base based (about 0.1B) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021 · maintained

- **What it does:** Learns author-style embeddings from many documents per author for authorship verification and attribution; MUD and CRUD are training-set variants and a multi-vector Qwen version exists.
- **Good at:** Authorship verification across genres; embeddings for similarity search.
- **Weak at:** Custom code (trust_remote_code); English; domain sensitivity.
- **Research note (no link, unverified):** Very popular on the Hub (over 150k downloads for MUD), with sentence-transformers conversions made by third parties.
- **Links:** [Hugging Face](https://huggingface.co/rrivera1849/LUAR-MUD)
- **Popularity:** 11 Hugging Face likes · 162,778 recent downloads · licence on record: apache-2.0

### PAN shared-task baselines (pan-code)

**library** · by PAN / Webis · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2009 · active

- **What it does:** Evaluation scripts and baselines for the yearly PAN tasks including authorship verification.
- **Good at:** Reproducible evaluation set-ups.
- **Weak at:** Repository is organised by campaign year, so finding the right baseline takes digging.
- **What people say:** Researchers rebuilding PAN datasets report that the TwitterDownloader tool throws a NullPointerException and cannot resolve Twitter links. Others ask where to get the decryption key for the gpg-encrypted fire14 files.
- **Links:** [Repo](https://github.com/pan-webis-de/pan-code)
- **Discussion:** [1](https://github.com/pan-webis-de/pan-code/issues/3) · [2](https://github.com/pan-webis-de/pan-code/issues/6) · [3](https://github.com/pan-webis-de/pan-code/issues/4)
- **Popularity:** 47 GitHub stars · licence on record: MIT

### Small authorship-verification fine-tunes (bert-authorship-verification, ModernBERT-base-authorship-verification)

**neural-model** · by community (swan07, gabrielloiseau) · 110M to 150M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (swan07); unlisted (ModernBERT) · released 2024 · maintained

- **What it does:** Pair or embedding models trained on PAN authorship-verification data.
- **Good at:** Quick same-author checks.
- **Weak at:** Little documentation; narrow training data.
- **Research note (no link, unverified):** A few thousand downloads for the BERT model.
- **Links:** [Hugging Face](https://huggingface.co/swan07/bert-authorship-verification)
- **Popularity:** 3,153 recent downloads · licence on record: mit

### Style-Embedding

**neural-model** · by Anna Wegmann et al. · RoBERTa-base (about 125M), 768-d embeddings params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on card · released 2022 · maintained

- **What it does:** Sentence-transformers model trained with triplet loss on a content-controlled authorship-verification variant so vectors capture style over topic.
- **Good at:** Style similarity independent of subject matter.
- **Weak at:** 512-token limit; licence not stated.
- **Research note (no link, unverified):** Tens of likes and thousands of monthly downloads; used as a standard style-embedding baseline.
- **Links:** [Hugging Face](https://huggingface.co/AnnaWegmann/Style-Embedding) · [Paper](https://arxiv.org/abs/2204.04907)
- **Family** (as declared on Hugging Face): fine-tuned from [RoBERTa (base, large)](../documents-text/multiple-choice-and-fill-mask-bert-era-tasks.md#roberta-base-large)
- **Popularity:** 28 Hugging Face likes · 7,905 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “This is a sentence-transformers model: It maps sentences & paragraphs to a 768 dimensional dense vector space and can be used for tasks like clustering or semantic search.” [source](https://huggingface.co/AnnaWegmann/Style-Embedding)
- **When to use it, from the project's page** (picked by a model, not rewritten): “This is a sentence-transformers model: It maps sentences & paragraphs to a 768 dimensional dense vector space and can be used for tasks like clustering or semantic search.” [source](https://huggingface.co/AnnaWegmann/Style-Embedding)

### stylo (R package)

**library** · by Computational Stylistics Group (Eder, Rybicki, Kestemont, Pielstrom) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2013 · maintained

- **What it does:** R package with a GUI for stylometric analysis, supervised classification, authorship verification (imposters) and rolling stylometry.
- **Good at:** Digital-humanities workflows with plots and cross-validation.
- **Weak at:** R-only; GPL.
- **What people say:** stylo is described as the academic go-to tool for stylometry, and it has a GUI. One user hit an error when choosing the Symbols option for PCA output in the GUI.
- **Links:** [Repo](https://github.com/computationalstylistics/stylo)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9717978) · [2](https://github.com/computationalstylistics/stylo/issues/52)
- **Popularity:** 232 GitHub stars
- **Discussions that name it:** [1](https://github.com/computationalstylistics/stylo/issues/19)

### stylometry (jpotts18)

**library** · by community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: unknown · released 2013 · stale

- **What it does:** NLTK-based Python learning project extracting style features then classifying with decision trees or K-means and PCA.
- **Good at:** Readable reference for classic feature engineering.
- **Weak at:** README says use as reference, no future development.
- **Research note (no link, unverified):** The author states no further development is planned.
- **Links:** [Repo](https://github.com/jpotts18/stylometry)
- **Popularity:** 149 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9732438) · [2](https://github.com/jpotts18/stylometry/issues/4)

## Where to watch

- PAN at CLEF (pan.webis.de)
- github.com/computationalstylistics
- Computational Humanities Research workshop
- r/DigitalHumanities
