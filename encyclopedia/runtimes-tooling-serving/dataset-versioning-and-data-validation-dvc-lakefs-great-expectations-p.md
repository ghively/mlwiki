# Dataset versioning and data validation (DVC, lakeFS, Great Expectations, Pandera)

*Family: [Runtimes, tooling & serving](README.md) · 7 entries · maturity: mature · researched 2026-12-05*

Tracks versions of datasets and model files next to code, and checks that data matches a schema or set of rules before it is used.

**Uses:** reproducing a training run with the exact data it used; branching and rolling back data in an object store; failing a pipeline when columns, types or ranges are wrong; storing large model and data files alongside git; writing data contracts between teams

## State of play

Versioning splits into git-side tools (DVC, Git LFS) and storage-side tools (lakeFS). lakeFS bought the DVC open-source project in November 2025 and says DVC stays Apache-2.0; DVC's releases have since slowed. A big licence trap: current lakeFS releases are under the Business Source License 1.1 (free for internal production use if unmodified, each version turns Apache-2.0 after four years), and access control was earlier removed from its open-source edition. Hugging Face replaced Git LFS with Xet storage on the Hub; its Apache-2.0 client (xet-core) only talks to Hub storage, so it is not a self-hosted option and is left out. On validation, Great Expectations (GX Core, Apache-2.0) and Pandera (MIT) are the main open Python choices; Soda Core moved to the Elastic License 2.0 with v4 and keeps publishing and monitoring in Soda Cloud. Deepchecks is AGPL and has had no release since December 2024. Evidently (Apache-2.0) also offers data quality tests but is mainly a drift and monitoring tool.

## What's still missing

There is still no simple, fully open tool that versions millions of small files quickly on a laptop; DVC slows down at that scale and lakeFS is no longer OSI-licensed. Validation tools are Python-only and stop at the dataframe or SQL table.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [DVC (Data Version Control)](#dvc-data-version-control) | tool-app | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Git LFS](#git-lfs) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Great Expectations (GX Core)](#great-expectations-gx-core) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [lakeFS](#lakefs) | tool-app | 2 GB | ≤16 GB | cpu | BUSL-1.1 for current releases (each version becomes Apache-2.0 after four years; older versions Apache-2.0) | active |
| [Pandera](#pandera) | library | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [Soda Core](#soda-core) | library | 0.3 GB | ≤16 GB | cpu | Elastic License 2.0 (v4; v3 packages were Apache-2.0) | active |
| [Deepchecks](#deepchecks) | library | 1 GB | ≤16 GB | cpu | AGPL-3.0 (monitoring ee folder commercial) | stale |

## Entries

### DVC (Data Version Control)

**tool-app** · by lakeFS / Treeverse (from Iterative.ai since 2025) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017 · maintained

- **What it does:** Command-line tool that versions data and models in cloud or local storage with pointers in git, plus light pipelines and experiment tracking.
- **Good at:** Git-style workflow, no server needed, reruns only changed pipeline stages, works with any language.
- **Weak at:** Slow with very many small files; git-like concepts are a hurdle for some scientists; release pace slowed in 2026 after the move to lakeFS.
- **What people say:** Hacker News users praise its reproducibility and language-agnostic pipelines. Others report dvc status taking minutes on large image sets and the need for fast NVMe cache with millions of small files, and some see it as more framework than tool.
- **Links:** [Repo](https://github.com/iterative/dvc) · [Home](https://dvc.org/blog/dvc-joins-lakefs-your-questions-answered/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41888937)

### Git LFS

**tool-app** · by GitHub and Git LFS contributors · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2015 · active

- **What it does:** Git extension that stores large files on a separate LFS server and keeps small pointer files in the repo.
- **Good at:** Works with GitHub, GitLab and most git hosts; simple once set up; clones fetch only the needed versions.
- **Weak at:** Needs an LFS server; no chunk-level dedup; failures when git-lfs is missing or an object is lost; hosted bandwidth can be costly.
- **What people say:** Hacker News users report smudge errors, broken pulls after a missing object and steep hosting costs; others say it is enable-and-forget once configured.
- **Links:** [Repo](https://github.com/git-lfs/git-lfs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=27134972) · [2](https://news.ycombinator.com/item?id=41330739)

### Great Expectations (GX Core)

**library** · by Great Expectations · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2017-12 · active

- **What it does:** Python framework for 'unit tests for data': declare expectations about tables and run them against dataframes or databases, with data docs reports.
- **Good at:** Large library of ready checks; readable, versioned data specs; good for vetting data from outside sources.
- **Weak at:** Many concepts and setup steps for small jobs; Python only.
- **What people say:** Hacker News users found it helpful for messy external data such as medical records, while skeptics said database constraints or plain pipeline tests often do the job.
- **Links:** [Repo](https://github.com/great-expectations/great_expectations)
- **Discussion:** [1](https://news.ycombinator.com/item?id=25745272)

### lakeFS

**tool-app** · by Treeverse · needs about 2 GB of memory (estimate) · runs on cpu · licence: BUSL-1.1 for current releases (each version becomes Apache-2.0 after four years; older versions Apache-2.0) · released 2020 · active

- **What it does:** Server that adds git-like branches, commits, merges and rollbacks on top of S3, Azure Blob or GCS object storage.
- **Good at:** Zero-copy branches over large data lakes; atomic commits; local quickstart via pip or Docker.
- **Weak at:** Source-available licence now; access control and some features need the paid edition; needs an object store such as S3, Azure Blob or GCS.
- **What people say:** In a Hacker News thread on removing access control lists from the open-source edition, users called it a bait-and-switch and one said they regretted adopting it; a later comment said pluggable auth softened the change.
- **Links:** [Repo](https://github.com/treeverse/lakeFS)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41061786)
- **How it works, from the project's page** (picked by a model, not rewritten): “It enables you to manage your data lake the way you manage your code.” [source](https://github.com/treeverse/lakeFS)
- **When to use it, from the project's page** (picked by a model, not rewritten): “With lakeFS you can build repeatable, atomic, and versioned data lake operations - from complex ETL jobs to data science and analytics.” [source](https://github.com/treeverse/lakeFS)

### Pandera

**library** · by Union.ai (open source) · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2018-11 · active

- **What it does:** Lightweight Python library for schema and data validation of dataframes, with class-based models that look like type hints.
- **Good at:** Small and code-first; supports pandas, polars, PySpark and more; easy to drop into functions and tests.
- **Weak at:** Static type-checker support is imperfect; no built-in reports or UI.
- **What people say:** One Hacker News user found it quite good for wrapping pandas inputs and outputs; another left it over mypy reliance, weak typing after DataFrame operations and clumsy runtime decorators.
- **Links:** [Repo](https://github.com/unionai-oss/pandera)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46120611)

### Soda Core

**library** · by Soda · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: Elastic License 2.0 (v4; v3 packages were Apache-2.0) · released 2022 · active

- **What it does:** Data quality and data contract engine: write YAML contracts and verify tables in SQL databases, warehouses and dataframes from the CLI or Python.
- **Good at:** Declarative YAML checks; many data source connectors; runs locally without an account.
- **Weak at:** ELv2 is not OSI open source; publishing contracts, results and anomaly monitoring need Soda Cloud.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/sodadata/soda-core)

### Deepchecks

**library** · by Deepchecks · needs about 1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 (monitoring ee folder commercial) · released 2021-10 · stale

- **What it does:** Python suites of checks for data integrity, train-test drift and model performance on tabular, NLP and vision data.
- **Good at:** Ready-made suites with HTML reports; covers data and model checks together.
- **Weak at:** No release since December 2024; AGPL is a hurdle for some companies.
- **What people say:** Users ask how to pull the problematic columns out of failed checks in a suite result, and report an AttributeError ('Styler' object has no attribute 'render') when running full_suite in a notebook.
- **Links:** [Repo](https://github.com/deepchecks/deepchecks) · [Home](https://pypi.org/project/deepchecks/)
- **Discussion:** [1](https://stackoverflow.com/questions/75803720) · [2](https://stackoverflow.com/questions/76419410)
- **Popularity:** 4,070 GitHub stars

## Where to watch

- DVC and lakeFS GitHub releases
- Great Expectations GX Core releases
- Pandera GitHub releases
- Hugging Face blog on Xet storage
- Hacker News threads on data version control
