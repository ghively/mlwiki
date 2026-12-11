# Dataset discovery and open-data repositories (Kaggle Datasets, OpenML, Zenodo, Google Dataset Search)

*Family: [Ecosystems, hubs & catalogs](README.md) · 8 entries · maturity: mature · researched 2026-12-05*

Websites, catalogues and client libraries for finding and downloading datasets to train or evaluate local models, beyond the Hugging Face Hub and Roboflow Universe.

**Uses:** finding a labelled dataset for a new task; pulling benchmark tables straight into Python for quick experiments; citing and archiving a dataset with a DOI; getting web-scale raw text for pretraining or filtering; describing your own dataset so search engines and loaders can find it

## State of play

Dataset finding is split between community hubs, research archives and search engines. Kaggle Datasets is the biggest community hub and its kagglehub client (Apache-2.0, release in October 2026) downloads straight into pandas or Hugging Face Datasets. OpenML is the open-source option for tabular ML: uniform datasets plus tasks, splits and benchmark suites, with an actively developed Python API that is mid-way through a move to a new V2 server API. Zenodo is the default general research archive with DOIs and versioned records, but in September 2026 it reported slowdowns from heavy crawler and AI-bot traffic and asked automated users to respect rate limits. Google Dataset Search, the Registry of Open Data on AWS and data.gov are catalogues that point to data hosted elsewhere, and Common Crawl is the main free web-scale crawl. MLCommons Croissant has become the shared metadata format: Kaggle, Hugging Face and OpenML all export it and mlcroissant can load any of them the same way. Papers with Code, once a common place to browse datasets by task, was shut down in July 2025 and its domain now redirects to Hugging Face's trending papers page, so it is not listed. Licensing is the recurring catch: almost every service hosts data under many different per-dataset licences.

## What's still missing

There is still no single search that covers all of these with reliable licence, size and freshness filters, and per-dataset licences must be checked one by one. Bulk downloads from research archives are increasingly rate-limited.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Common Crawl](#common-crawl) | tool-app | ? | ? | browser, cpu | Free; Common Crawl terms of use grant a limited licence, and the crawled pages keep their third-party rights. | active |
| [Data.gov](#datagov) | tool-app | ? | ? | browser | Free government catalogue; each dataset lists its own terms. | active |
| [Google Dataset Search](#google-dataset-search) | tool-app | ? | ? | browser | Free search service; it only indexes, and each dataset carries the licence of its source site. | active |
| [Kaggle Datasets (with kagglehub client)](#kaggle-datasets-with-kagglehub-client) | tool-app | 0.1 GB | ≤16 GB | browser, cpu | Free service; an account is needed for API downloads and some datasets; each dataset carries its own licence. kagglehub client is Apache-2.0. | active |
| [MLCommons Croissant (mlcroissant)](#mlcommons-croissant-mlcroissant) | library | 0.1 GB | ≤16 GB | cpu | Code Apache-2.0; specification CC BY-ND 4.0. | active |
| [OpenML (platform and openml-python)](#openml-platform-and-openml-python) | library | 0.2 GB | ≤16 GB | cpu | openml-python is BSD-3-Clause; the platform is open source; dataset licences vary per dataset. | active |
| [Registry of Open Data on AWS](#registry-of-open-data-on-aws) | tool-app | ? | ? | browser | Free catalogue; datasets are owned by third parties under their own licences; the registry metadata repository is Apache-2.0. | maintained |
| [Zenodo](#zenodo) | tool-app | ? | ? | browser | Free research repository; uploaders choose the licence per record and closed or embargoed records exist; metadata is CC0; the zenodo/zenodo code repository is GPL-2.0. | active |

## Entries

### Common Crawl

**tool-app** · by Common Crawl Foundation (non-profit) · memory need unknown · runs on browser, cpu · licence: Free; Common Crawl terms of use grant a limited licence, and the crawled pages keep their third-party rights. · released 2007 · active

- **What it does:** Free, open archive of monthly web crawls (hundreds of billions of pages since 2007) with URL and CDX indexes and web graphs.
- **Good at:** The usual raw source for building or filtering web-text corpora; can be sampled by URL or domain through the indexes rather than downloaded whole.
- **Weak at:** Raw and noisy; needs heavy filtering and deduplication; copyright and personal data in pages remain the user's problem; full crawls are far beyond a single machine's disk.
- **What people say:** One commenter who says they work at Common Crawl says some of the best projects they have seen are side projects using the free data. Another points to a hyperlink graph derived from it.
- **Links:** [Home](https://commoncrawl.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9768057) · [2](https://news.ycombinator.com/item?id=9661892)

### Data.gov

**tool-app** · by U.S. General Services Administration (TTS) · memory need unknown · runs on browser · licence: Free government catalogue; each dataset lists its own terms. · released 2009-05 · active

- **What it does:** Catalogue of more than half a million U.S. government datasets from federal and other agencies, linking to the publishing agency's files.
- **Good at:** Official public-sector tabular and geospatial data for forecasting, tabular ML and evaluation sets.
- **Weak at:** A catalogue of links, so formats and quality vary and many entries are not machine-learning ready; U.S. only.
- **What people say:** Older comments are disappointed: one says the site is mostly noise so far and needs more curation, and another calls it a disappointment that could improve.
- **Links:** [Home](https://data.gov/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=941040) · [2](https://news.ycombinator.com/item?id=955111)

### Google Dataset Search

**tool-app** · by Google · memory need unknown · runs on browser · licence: Free search service; it only indexes, and each dataset carries the licence of its source site. · released 2018 · active

- **What it does:** Search engine over dataset pages across the web that publish schema.org Dataset (or DCAT) metadata, with a site: operator to narrow to one host.
- **Good at:** Finding datasets across government portals, university repositories, Kaggle and Hugging Face in one query; any publisher can get indexed by adding structured metadata.
- **Weak at:** Only as good as publishers' metadata; weak filtering by format, size or freshness; results can be cluttered with copies of the same data.
- **What people say:** Hacker News commenters liked that it covers more sources than portal-only search but wanted filters for format, rows and freshness, said stale data is the biggest blocker, and some worried Google might shut it down.
- **Links:** [Home](https://datasetsearch.research.google.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=17919297) · [2](https://news.ycombinator.com/item?id=40657937)

### Kaggle Datasets (with kagglehub client)

**tool-app** · by Kaggle (Google) · needs about 0.1 GB of memory (estimate) · runs on browser, cpu · licence: Free service; an account is needed for API downloads and some datasets; each dataset carries its own licence. kagglehub client is Apache-2.0. · released 2016 · active

- **What it does:** Large community hub of user-uploaded public datasets with previews, notebooks and versioning; kagglehub downloads datasets, models and competition files into a local cache and can load files straight into a pandas DataFrame or a Hugging Face Dataset.
- **Good at:** Breadth of ready-to-use tabular, image and text datasets; quick preview and example notebooks; simple Python download with caching; Croissant metadata export.
- **Weak at:** Quality and licences vary widely between uploads; many datasets are re-uploads of other sources; login and token needed for some downloads.
- **What people say:** On Hacker News, one long-time user said the data is normally high quality and well documented but advised checking each dataset's licence; others objected to calling datasets public when an account is needed to download them.
- **Links:** [Repo](https://github.com/Kaggle/kagglehub) · [Home](https://www.kaggle.com/datasets)
- **Discussion:** [1](https://news.ycombinator.com/item?id=16676908)
- **Popularity:** 562 GitHub stars · licence on record: Apache-2.0

### MLCommons Croissant (mlcroissant)

**library** · by MLCommons · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Code Apache-2.0; specification CC BY-ND 4.0. · released 2024 · active

- **What it does:** JSON-LD metadata format for ML datasets built on schema.org Dataset, covering metadata, files, record structure and ML semantics; mlcroissant reads a Croissant file and iterates over its records.
- **Good at:** One loader for datasets from Kaggle, Hugging Face and OpenML, which all export Croissant; makes datasets visible to Google Dataset Search; TFDS integration.
- **Weak at:** Only a description layer, not a host; coverage depends on publishers filling the fields well; spec licence limits redistributing modified versions.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/mlcommons/croissant)
- **How it works, from the project's page** (picked by a model, not rewritten): “Croissant 🥐 is a high-level format for machine learning datasets that combines metadata, resource file descriptions, data structure, and default ML semantics into a single file; it works with existing datasets to make them easier to find, use, and support with tools.” [source](https://github.com/mlcommons/croissant)

### OpenML (platform and openml-python)

**library** · by OpenML community · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: openml-python is BSD-3-Clause; the platform is open source; dataset licences vary per dataset. · released 2014 · active

- **What it does:** Open-source platform of thousands of uniformly formatted datasets plus tasks (with fixed cross-validation splits), flows and runs; the Python API fetches datasets and tasks by name or ID and loads curated benchmark suites.
- **Good at:** Reproducible tabular ML experiments; benchmark suites used for AutoML comparisons; consistent metadata and splits; APIs for Python, R, Java and REST.
- **Weak at:** Mostly small and medium tabular data, little for vision or language; last PyPI release (0.15.1) is from January 2025 while newer work sits on GitHub; mid-way through a server API change.
- **What people say:** One commenter reports using OpenML datasets for regression and classification benchmarks, and sharing the results.
- **Links:** [Repo](https://github.com/openml/openml-python) · [Home](https://www.openml.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47216801)
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenML-Python provides an easy-to-use and straightforward Python interface for OpenML, an online platform for open science collaboration in machine learning.” [source](https://github.com/openml/openml-python)

### Registry of Open Data on AWS

**tool-app** · by Amazon Web Services · memory need unknown · runs on browser · licence: Free catalogue; datasets are owned by third parties under their own licences; the registry metadata repository is Apache-2.0. · released unknown · maintained

- **What it does:** Catalogue of large public datasets hosted on AWS (often in S3 buckets), each described by a YAML file with licence, update frequency and usage examples.
- **Good at:** Very large scientific, geospatial, genomics and imagery datasets that can be pulled directly over HTTP or S3; contributions by pull request.
- **Weak at:** Datasets are huge and assume cloud-style access tools; quality and upkeep depend on each provider; not curated for ML tasks.
- **What people say:** One commenter reports working with some of the registry's S3 buckets, which hold very many objects and have no public inventory, and says serial listing with the AWS CLI would be too slow.
- **Links:** [Repo](https://github.com/awslabs/open-data-registry) · [Home](https://registry.opendata.aws/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49155662)

### Zenodo

**tool-app** · by CERN and OpenAIRE · memory need unknown · runs on browser · licence: Free research repository; uploaders choose the licence per record and closed or embargoed records exist; metadata is CC0; the zenodo/zenodo code repository is GPL-2.0. · released 2013 · active

- **What it does:** General-purpose research archive where datasets, model weights and code are published as versioned records, each with its own DataCite DOI, and reachable by open APIs and OAI-PMH.
- **Good at:** Citable, permanent copies of research datasets and weights; versioning so a cited version never changes; accepts any format and discipline.
- **Weak at:** Discovery and search are basic; no previews or loaders for ML; in 2026 slowdowns and failed downloads from heavy bot traffic led to tighter rate limits for automated use.
- **What people say:** Users ask how to archive a new GitHub release so the Zenodo record shows the latest version, and how to get a DOI for a non-GitHub repository. One thread reports HTTP 429 errors when using wget on a large Zenodo download.
- **Links:** [Repo](https://github.com/zenodo/zenodo) · [Home](https://about.zenodo.org/)
- **Discussion:** [1](https://stackoverflow.com/questions/69879847) · [2](https://stackoverflow.com/questions/33882099) · [3](https://stackoverflow.com/questions/67983375)

## Where to watch

- Kaggle/kagglehub releases
- openml/openml-python (V2 API migration)
- mlcommons/croissant spec and mlcroissant releases
- blog.zenodo.org for service and rate-limit changes
- awslabs/open-data-registry new dataset pull requests
