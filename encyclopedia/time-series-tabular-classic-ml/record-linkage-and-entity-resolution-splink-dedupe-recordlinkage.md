# Record linkage and entity resolution (Splink, dedupe, recordlinkage)

*Family: [Time series, tabular & classic ML](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Finds records that refer to the same real-world person, company or product across messy tables, and merges duplicates without a shared ID.

**Uses:** De-duplicating customer, patient or supplier lists; Linking two datasets that have no common key; Master data management; Product matching across catalogues; Address normalisation as a first step

## State of play

The standard approach is probabilistic: block candidate pairs cheaply, score them with a Fellegi-Sunter style model or a learned classifier, then cluster. Splink (UK Ministry of Justice) is the current community favourite, running unsupervised on DuckDB (a million records on a laptop in about a minute, by its own claim) or on Spark for hundreds of millions. dedupe and recordlinkage are older, still widely used Python tools; dedupe learns from a few labelled pairs. Zingg offers an active-learning approach on Spark under AGPL. Deep-learning matchers (Ditto, DeepMatcher) use pretrained language models and can beat classical features on text-heavy products, but need labelled pairs and GPU time. Open problems are scale without a cluster, explaining match decisions, and cheap labelling.

## What's still missing

No maintained, widely adopted pretrained matcher on Hugging Face Hub (only a few small repos matched a search). A permissively licensed, GPU-light deep matcher is missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [dedupe](#dedupe) | library | 2 GB | ≤16 GB | cpu | MIT | maintained |
| [libpostal](#libpostal) | library | 3 GB | ≤16 GB | cpu | MIT | maintained |
| [pyJedAI](#pyjedai) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [RapidFuzz](#rapidfuzz) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [recordlinkage (Python Record Linkage Toolkit)](#recordlinkage-python-record-linkage-toolkit) | library | 2 GB | ≤16 GB | cpu | BSD-3-Clause | maintained |
| [Splink](#splink) | library | 2 GB | ≤16 GB | cpu | MIT | active |
| [Zingg](#zingg) | library | 4 GB | ≤16 GB | cpu | AGPL-3.0 (commercial licence on request) | active |
| [DeepMatcher](#deepmatcher) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | BSD-3-Clause | stale |
| [Ditto](#ditto) | neural-model | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [py_entitymatching (Magellan)](#py_entitymatching-magellan) | library | 2 GB | ≤16 GB | cpu | BSD-3-Clause | stale |

## Entries

### dedupe

**library** · by DataMade · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2014-04 · maintained

- **What it does:** Active-learning de-duplication and record linkage in Python: you label a handful of pairs, it learns blocking rules and a classifier, then clusters.
- **Good at:** Learns from small amounts of labelling; long track record; works on a laptop for modest data.
- **Weak at:** Memory use grows with data size; releases are slow (the last in August 2024).
- **What people say:** A long thread documents a repeatable MemoryError at 20 million records while 1 and 10 million worked; maintainers suggested capping chunk size and storing blocks outside RAM, and said they would not add an option to skip blocking.
- **Links:** [Repo](https://github.com/dedupeio/dedupe) · [Home](https://pypi.org/project/dedupe/)
- **Discussion:** [1](https://github.com/dedupeio/dedupe/issues/529) · [2](https://github.com/dedupeio/dedupe/issues/436)
- **Popularity:** 4,533 GitHub stars · licence on record: MIT

### libpostal

**library** · by community (OpenVenues) · n/a (statistical model trained on OpenStreetMap and OpenAddresses) params · needs about 3 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** A C library that parses and normalises street addresses in many countries, with Python bindings, a common pre-step before matching.
- **Good at:** Turns messy addresses into comparable components for linkage.
- **Weak at:** Needs a large model data download at install; last push May 2026.
- **Links:** [Repo](https://github.com/openvenues/libpostal)
- **Popularity:** 4,932 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This library helps convert the free-form addresses that humans use into clean normalized forms suitable for machine comparison and full-text indexing.” [source](https://github.com/openvenues/libpostal)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=44509591) · [2](https://news.ycombinator.com/item?id=44508483) · [3](https://news.ycombinator.com/item?id=44506770) · [4](https://news.ycombinator.com/item?id=44506687)

### pyJedAI

**library** · by AI Team, University of Athens · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2022-09 · active

- **What it does:** Builds entity resolution pipelines in Python from blocking, filtering and matching steps, including embedding and transformer-based ones.
- **Good at:** Mix and match of classic and language-model steps in one pipeline; research-backed.
- **Weak at:** Small community.
- **Links:** [Repo](https://github.com/AI-team-UoA/pyJedAI) · [Home](https://pypi.org/project/pyjedai/)
- **Popularity:** 102 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “An open-source library that leverages Python’s data science ecosystem to build powerful end-to-end Entity Resolution workflows.” [source](https://github.com/AI-team-UoA/pyJedAI)
- **Discussions that name it:** [1](https://github.com/AI-team-UoA/pyJedAI/issues/30) · [2](https://github.com/AI-team-UoA/pyJedAI/issues/26) · [3](https://github.com/AI-team-UoA/pyJedAI/issues/25) · [4](https://github.com/AI-team-UoA/pyJedAI/issues/20) · [5](https://github.com/AI-team-UoA/pyJedAI/issues/11)

### RapidFuzz

**library** · by community (Max Bachmann) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · active

- **What it does:** Very fast fuzzy string metrics (Levenshtein, Jaro-Winkler, token set ratio) in C++ with a Python API, used as the comparison step in many matching pipelines.
- **Good at:** The quick way to compare names and addresses at scale; a building block for custom linkage.
- **Weak at:** String similarity only; no blocking, clustering or learning.
- **What people say:** Commenters describe it as a clean C and Python integration whose algorithms are easy to check against published pseudocode, and say it is a lot faster than fuzzywuzzy, which it can be swapped in for.
- **Links:** [Repo](https://github.com/rapidfuzz/RapidFuzz)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41187129) · [2](https://news.ycombinator.com/item?id=26259678)
- **Popularity:** 4,234 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41916354)

### recordlinkage (Python Record Linkage Toolkit)

**library** · by community (Jonathan de Bruin) · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2016-06 · maintained

- **What it does:** A modular toolkit with indexing (blocking), comparison, classification (supervised, ECM and unsupervised) and evaluation steps built on pandas.
- **Good at:** Clean, teachable pipeline with many string comparators and classic classifiers.
- **Weak at:** Pandas-based, so memory heavy on big inputs; last PyPI release July 2023.
- **What people say:** A still-open issue reports memory errors on pair indexing for two CSVs of 1M and 650k rows. Another reports an SSL certificate failure loading its sample dataset.
- **Links:** [Repo](https://github.com/J535D165/recordlinkage) · [Home](https://pypi.org/project/recordlinkage/)
- **Discussion:** [1](https://github.com/J535D165/recordlinkage/issues/33) · [2](https://github.com/J535D165/recordlinkage/issues/42)
- **Popularity:** 1,067 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/J535D165/recordlinkage/issues/144)

### Splink

**library** · by UK Ministry of Justice (Analytical Services) · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2020-03 · active

- **What it does:** Probabilistic record linkage based on the Fellegi-Sunter model, with SQL backends (DuckDB, Spark, Athena and more), unsupervised training, term-frequency adjustments and interactive visual diagnostics.
- **Good at:** Fast, explainable linkage with no labelled data needed; diagnostics charts; version 5 released in 2026.
- **Weak at:** Quality hinges on choosing sensible blocking rules and comparisons; embedding-based similarity only recently added (DuckDB only).
- **What people say:** A well-read feature thread asked for embedding-based similarity; commenters offered SQL workarounds, and cosine-similarity support for DuckDB was merged in 2026 with Spark still pending. Another long open thread asks whether term-frequency adjustment can avoid needing an exact-match level.
- **Links:** [Repo](https://github.com/moj-analytical-services/splink) · [Home](https://pypi.org/project/splink/)
- **Discussion:** [1](https://github.com/moj-analytical-services/splink/issues/1011) · [2](https://github.com/moj-analytical-services/splink/issues/2006)
- **Popularity:** 2,622 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Splink is a Python package for probabilistic record linkage (entity resolution) that allows you to deduplicate and link records from datasets that lack unique identifiers.” “Splink's linkage algorithm is based on Fellegi-Sunter's model of record linkage, with various customisations to improve accuracy.” [source](https://github.com/moj-analytical-services/splink)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Splink is not well suited to linking a single column containing a 'bag of words'.” [source](https://github.com/moj-analytical-services/splink)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50182626) · [2](https://news.ycombinator.com/item?id=50181617)

### Zingg

**library** · by Zingg AI · needs about 4 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 (commercial licence on request) · released 2022-08 · active

- **What it does:** Active-learning entity resolution on Spark with a Python API: label a few pairs interactively, then it blocks, matches and assigns cluster IDs across large datasets.
- **Good at:** Scales to large data on Spark or cloud warehouses; interactive labelling workflow.
- **Weak at:** Needs a Spark runtime, and AGPL licensing; heavier than DuckDB-based tools for small data.
- **What people say:** Very long issue threads revolve around match types such as NULL_OR_BLANK causing a null pointer error and the labelled pair counts showing as zero in the notebook flow, which suggests a steep setup curve.
- **Links:** [Repo](https://github.com/zinggAI/zingg) · [Home](https://pypi.org/project/zingg/)
- **Discussion:** [1](https://github.com/zinggAI/zingg/issues/818) · [2](https://github.com/zinggAI/zingg/issues/842)
- **Popularity:** 1,280 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Zingg is an ML based tool for master data management and entity resolution.” [source](https://github.com/zinggAI/zingg)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33122959)

### DeepMatcher

**neural-model** · by University of Wisconsin (anhaidgroup) · n/a (small) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: BSD-3-Clause · released 2018-04 · stale

- **What it does:** Deep-learning entity matching with RNN, attention and hybrid models over attribute pairs.
- **Good at:** An early reference for deep entity matching with research-grade baselines.
- **Weak at:** Last release June 2021, older dependencies.
- **Links:** [Repo](https://github.com/anhaidgroup/deepmatcher) · [Home](https://pypi.org/project/deepmatcher/)
- **Popularity:** 622 GitHub stars · licence on record: BSD-3-Clause
- **How it works, from the project's page** (picked by a model, not rewritten): “DeepMatcher is a Python package for performing entity and text matching using deep learning.” [source](https://github.com/anhaidgroup/deepmatcher)
- **Discussions that name it:** [1](https://github.com/anhaidgroup/deepmatcher/issues/96) · [2](https://github.com/anhaidgroup/deepmatcher/issues/67) · [3](https://github.com/anhaidgroup/deepmatcher/issues/57) · [4](https://github.com/anhaidgroup/deepmatcher/issues/15) · [5](https://github.com/anhaidgroup/deepmatcher/issues/108)

### Ditto

**neural-model** · by Megagon Labs · 66M with the default DistilBERT (BERT and ALBERT also supported) params · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2020-04 · stale

- **What it does:** Fine-tunes a pretrained language model to decide whether two records refer to the same entity, with data-augmentation and domain knowledge injection.
- **Good at:** Strong on text-heavy products and dirty data when you have labelled pairs; small enough to fine-tune on one GPU.
- **Weak at:** Needs labelled pairs; research code with no push since April 2024; pairwise scoring still needs blocking.
- **Links:** [Repo](https://github.com/megagonlabs/ditto) · [Paper](https://arxiv.org/abs/2004.00584)
- **Popularity:** 321 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Ditto is an entity matching (EM) solution based on pre-trained language models such as BERT.” [source](https://github.com/megagonlabs/ditto)
- **Discussions that name it:** [1](https://github.com/megagonlabs/ditto/issues/9) · [2](https://github.com/megagonlabs/ditto/issues/24)

### py_entitymatching (Magellan)

**library** · by University of Wisconsin (anhaidgroup) · needs about 2 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2016-08 · stale

- **What it does:** A how-to-guide-driven entity matching toolkit with blocking, feature generation and machine-learning matchers on pandas.
- **Good at:** Careful end-to-end workflow with debugging tools.
- **Weak at:** Last release February 2024; pandas-bound scale.
- **What people say:** Several threads report a PyQt4 ImportError when using the labelling step, and a ModuleNotFoundError for py_entitymatching when installed in PyCharm.
- **Links:** [Repo](https://github.com/anhaidgroup/py_entitymatching) · [Home](https://pypi.org/project/py-entitymatching/)
- **Discussion:** [1](https://stackoverflow.com/questions/41944134) · [2](https://stackoverflow.com/questions/69162951)
- **Popularity:** 195 GitHub stars · licence on record: BSD-3-Clause
- **Discussions that name it:** [1](https://github.com/anhaidgroup/py_entitymatching/issues/156) · [2](https://github.com/anhaidgroup/py_entitymatching/pull/3)

## Where to watch

- github.com/moj-analytical-services/splink
- github.com/dedupeio/dedupe
- github.com/zinggAI/zingg
- r/datascience
- r/dataengineering
