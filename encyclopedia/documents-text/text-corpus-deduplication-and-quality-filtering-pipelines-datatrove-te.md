# Text corpus deduplication and quality filtering pipelines (datatrove, text-dedup, Data-Juicer)

*Family: [Documents & text](README.md) · 7 entries · maturity: mature · researched 2026-12-05*

Libraries and methods that remove exact and near-duplicate documents and filter out low-quality text, so a corpus is clean before pretraining or fine-tuning.

**Uses:** near-duplicate removal in a scraped web or document corpus; cleaning a fine-tuning set before training a small model; heuristic quality filters (length, symbols, repetition, language); finding benchmark contamination in training data; building a pretraining mix from Common Crawl

## State of play

MinHash with LSH is the standard near-duplicate method, with SimHash, suffix arrays and Bloom filters used for other kinds of duplicates. datasketch is the usual Python library for small and medium jobs. For whole pipelines, Hugging Face's DataTrove (used to build FineWeb), Alibaba's Data-Juicer (200+ operators across text and other media) and NVIDIA's NeMo Curator (GPU-accelerated with RAPIDS, plus a CPU text path) are all very active in late 2026, and each runs on one machine or scales out with Slurm or Ray. text-dedup is a lighter collection of ready-made dedup scripts. AI2's Dolma toolkit (Rust Bloom-filter dedup and Gopher/C4-style taggers) has been quiet since September 2025. All of these fit in modest memory for small corpora. At terabyte scale they need careful staging, and single-machine runs can run out of memory.

## What's still missing

There is no easy single-machine path for terabyte-scale fuzzy dedup: users hit memory limits and hangs without careful partitioning. Quality classifiers are tuned for English web text, with little help for other languages or domain-specific data.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Data-Juicer](#data-juicer) | library | 4 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [datasketch](#datasketch) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [DataTrove](#datatrove) | library | 4 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [MinHash with locality-sensitive hashing (MinHash-LSH)](#minhash-with-locality-sensitive-hashing-minhash-lsh) | classical-method | 0.5 GB | ≤16 GB | cpu | n/a (algorithm) | maintained |
| [NeMo Curator](#nemo-curator) | library | 16 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | active |
| [text-dedup](#text-dedup) | library | 2 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Dolma toolkit](#dolma-toolkit) | tool-app | 2 GB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### Data-Juicer

**library** · by Alibaba (ModelScope) · needs about 4 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-09 · active

- **What it does:** Data processing system with 200+ operators (mappers, filters, deduplicators) for text, image, audio, video and multimodal data, configured with recipes and run locally or on Ray.
- **Good at:** Broad operator set, including exact, SimHash and MinHash dedup, word-count and contamination filters, and LLM-based filter and extract operators; runs from a laptop CLI up to Ray clusters; frequent releases (1.6.3 in November 2026).
- **Weak at:** Some deduplicators are single-machine only and others Ray-only, which used to fail late with confusing errors. That was fixed with preflight config checks in 2026. Its many features make it heavier to learn than a single-purpose tool.
- **What people say:** A user reported that pairing single-machine deduplicators with the Ray executor failed late with an unclear TypeError and asked for fail-fast checks. Maintainers added preflight config validation and closed the issue in August 2026.
- **Links:** [Repo](https://github.com/modelscope/data-juicer)
- **Discussion:** [1](https://github.com/datajuicer/data-juicer/issues/1019)

### datasketch

**library** · by Eric Zhu (community) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2015-04 · active

- **What it does:** Python library of probabilistic data structures: MinHash, weighted MinHash, HyperLogLog, and MinHash LSH, LSH Forest and LSH Ensemble indexes for similarity search.
- **Good at:** The standard, simple way to do MinHash near-duplicate detection in Python; optional Redis or Cassandra storage for LSH indexes; 2.0.0 released July 2026.
- **Weak at:** Pure Python speed. Large-scale users move to Rust (gaoya, rensa), GPU (NeMo Curator) or distributed pipelines.
- **What people say:** On Hacker News one commenter recommended datasketch as the tool they would now use for MinHash dedup. The author of the Rust library gaoya said datasketch is good but was not fast enough for their large-scale clustering.
- **Links:** [Repo](https://github.com/ekzhu/datasketch)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40872438)
- **Popularity:** 2,988 GitHub stars · licence on record: MIT

### DataTrove

**library** · by Hugging Face · needs about 4 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023-12 · active

- **What it does:** Toolkit of pipeline blocks for reading, filtering, deduplicating and writing large text datasets. Executors run locally with multiple workers, on Slurm, on Ray or on Hugging Face Jobs.
- **Good at:** MinHash, sentence-level exact and exact-substring dedup; rule filters and stats; the code behind FineWeb; resumable runs; a newer InferenceRunner block for vLLM, SGLang or OpenAI-compatible generation.
- **Weak at:** The MinHash stages need tuning (task counts, open files) at large scale, and very big single-machine runs can hang. The memory figure is for a small local run; large corpora need far more disk and RAM.
- **What people say:** A user deduplicating about 750 GB on one big server reported that the MinHash bucket stage froze the machine. The maintainer suggested raising the stage-2 task count to a multiple of the bucket count and using the main branch.
- **Links:** [Repo](https://github.com/huggingface/datatrove) · [Paper](https://arxiv.org/html/2406.17557v2)
- **Discussion:** [1](https://github.com/huggingface/datatrove/issues/222)
- **Popularity:** 3,444 GitHub stars · licence on record: Apache-2.0

### MinHash with locality-sensitive hashing (MinHash-LSH)

**classical-method** · by Andrei Broder (AltaVista/DEC), 1997 · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: n/a (algorithm) · released 1997 · maintained

- **What it does:** Estimates Jaccard similarity between documents (as sets of shingles) from short hash signatures, and uses LSH bucketing to find likely near-duplicate pairs without comparing every pair.
- **Good at:** Near-duplicate detection at web scale with a tunable similarity threshold; the default method in DataTrove, text-dedup, Data-Juicer and NeMo Curator. SimHash is the related method for cosine-style similarity.
- **Weak at:** Results are approximate (probabilistic). It only sees surface overlap, not paraphrases, and shingle size, thresholds and band settings need tuning.
- **What people say:** Hacker News commenters note MinHash is probabilistic and best used to avoid an all-pairs comparison. One found embeddings with approximate nearest-neighbour search gave better trade-offs than SimHash-based LSH, at the cost of computing embeddings.
- **Links:** [Home](https://en.wikipedia.org/wiki/MinHash)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40872438)

### NeMo Curator

**library** · by NVIDIA · needs about 16 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-05 · active

- **What it does:** GPU-accelerated curation toolkit for text, image, video and audio: exact, fuzzy and substring dedup, quality filtering and classifiers, plus synthetic data generation through an OpenAI-compatible inference server and Data Designer.
- **Good at:** Fast fuzzy dedup and classifier filtering on NVIDIA GPUs (RAPIDS plus Ray); the pipeline behind Nemotron-CC; covers both curation and synthetic data in one toolkit.
- **Weak at:** The GPU text path needs Linux x86_64, CUDA 13 and about 16 GB of GPU memory; the CPU path (text_cpu extra) is smaller. Dependency pins can clash, for example text_cpu pulling transformers 5.
- **What people say:** An open issue reports that the CPU text install resolves to transformers 5, which breaks tokenizer stages, and that capping it conflicts with the synthetic-data extra.
- **Links:** [Repo](https://github.com/NVIDIA-NeMo/Curator) · [Home](https://docs.nvidia.com/nemo/curator/curate-text/synthetic/inference-server.md)
- **Discussion:** [1](https://github.com/NVIDIA-NeMo/Curator/issues/2551)
- **Popularity:** 1,882 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “NeMo Curator helps ML engineers and data teams build repeatable, GPU-accelerated pipelines that load, filter, deduplicate, and transform large text, image, video, and audio datasets for AI training.” [source](https://github.com/NVIDIA-NeMo/Curator)

### text-dedup

**library** · by Chenghao Mou (community) · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021-03 · maintained

- **What it does:** Collection of ready-to-use text dedup scripts configured with TOML: MinHash plus LSH, 64- or 128-bit SimHash, suffix-array substring dedup, Bloom filter and exact hashing.
- **Good at:** Quick, readable reference implementations of every common dedup method; easy to run on a Hugging Face dataset on one machine.
- **Weak at:** Not built for low-memory or terabyte-scale runs on one box. The maintainer advises staged, partitioned processing for that. The suffix-array method relies on a third-party submodule. Last commit March 2026.
- **What people say:** A user with about a billion records on a 64-core, 128 GB machine could only dedup about 30 million at a time. The maintainer said the scripts were not designed for that low-memory case and suggested a staged, partitioned rewrite.
- **Links:** [Repo](https://github.com/ChenghaoMou/text-dedup)
- **Discussion:** [1](https://github.com/ChenghaoMou/text-dedup/issues/105)

### Dolma toolkit

**tool-app** · by Allen Institute for AI (AI2) · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023-07 · stale

- **What it does:** Toolkit used to build the Dolma pretraining corpus for OLMo: taggers (Gopher, C4, OpenWebText rules) mark documents for filtering, and a Rust Bloom filter removes duplicates.
- **Good at:** Fast, parallel Bloom-filter dedup and rule taggers over billions of documents on one machine or a cluster; supports custom taggers and S3-compatible storage.
- **Weak at:** Bloom-filter dedup finds exact duplicates, not fuzzy near-duplicates. Little activity since September 2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/allenai/dolma)
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository houses the Dolma Toolkit, which enables curation of large datasets for (pre)-training ML models.” [source](https://github.com/allenai/dolma)

## Where to watch

- <https://github.com/huggingface/datatrove>
- <https://github.com/modelscope/data-juicer>
- <https://github.com/NVIDIA-NeMo/Curator>
- <https://github.com/ekzhu/datasketch>
