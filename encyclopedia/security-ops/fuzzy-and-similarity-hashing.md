# Fuzzy and similarity hashing

*Family: [Security & ops](README.md) · 9 entries · maturity: mature · researched 2026-12-02*

Produces a short digest of a file such that similar files get similar digests, so near-duplicates and variants can be found without storing or comparing the whole content.

**Uses:** Cluster malware samples into variants; Find near-duplicate documents or firmware images; Pivot on a sample by import table or ELF symbol similarity; De-duplicate large corpora before training

## State of play

Two algorithms dominate in practice: ssdeep (context-triggered piecewise hashing, the oldest) and TLSH (locality-sensitive, byte-distribution based), and both are supported by VirusTotal and MalwareBazaar style services. TLSH is the one analysts generally prefer for binaries; ssdeep is still everywhere because it is old, simple and fast. Both are non-neural and run anywhere. Format-aware variants (impfuzzy for PE imports, telfhash for ELF symbols) and generic similarity hashing (MinHash, SimHash, LZJD) fill gaps. TLSH 5.x recently changed its default output to include a T1 version prefix, which caused a packaging ABI scare in Debian. Hashes only find near-copies; they do not understand function-level or semantic similarity.

## What's still missing

No standard fuzzy hash for semantic or function-level similarity; that is the territory of learned binary code embeddings (see the binary code similarity category).

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [datasketch (MinHash and LSH)](#datasketch-minhash-and-lsh) | library | 0.5 GB | ≤16 GB | cpu | MIT | active |
| [LZJD (pyLZJD)](#lzjd-pylzjd) | classical-method | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [ssdeep](#ssdeep) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser | GPL-2.0 | maintained |
| [TLSH](#tlsh) | classical-method | 0.1 GB | ≤16 GB | cpu, browser | Apache-2.0 OR BSD-3-Clause (dual, choose one) | maintained |
| [impfuzzy](#impfuzzy) | classical-method | 0.1 GB | ≤16 GB | cpu | GPL-2.0 | stale |
| [python-ssdeep](#python-ssdeep) | library | 0.1 GB | ≤16 GB | cpu | LGPL-3.0 | stale |
| [sdhash](#sdhash) | classical-method | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [simhash-py](#simhash-py) | library | 0.1 GB | ≤16 GB | cpu | MIT | stale |
| [telfhash](#telfhash) | classical-method | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | stale |

## Entries

### datasketch (MinHash and LSH)

**library** · by community (ekzhu) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2015-03 · active

- **What it does:** Python library for MinHash, weighted MinHash, LSH, LSH Forest, HyperLogLog and HNSW, the standard toolbox for set-similarity near-duplicate search.
- **Good at:** Near-duplicate detection over millions of documents or feature sets with tunable thresholds.
- **Weak at:** Works on sets of features you must extract yourself; not a drop-in file hash.
- **Research note (no link, unverified):** Very widely used for de-duplication.
- **Links:** [Repo](https://github.com/ekzhu/datasketch)
- **Popularity:** 2,988 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/ekzhu/datasketch/pull/286) · [2](https://github.com/ekzhu/datasketch/pull/232) · [3](https://github.com/ekzhu/datasketch/pull/53)

### LZJD (pyLZJD)

**classical-method** · by Edward Raff · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018-09 · maintained

- **What it does:** Lempel-Ziv Jaccard Distance: a compression-based similarity that sketches a file by its LZ dictionary and compares sketches, usable for clustering.
- **Good at:** Fast approximate compression-distance on large sets of binaries, with a sklearn-friendly Python package.
- **Weak at:** Less ecosystem support than ssdeep or TLSH; no service has adopted it as a standard digest.
- **Links:** [Repo](https://github.com/EdwardRaff/pyLZJD)
- **Popularity:** 34 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/EdwardRaff/pyLZJD/pull/7) · [2](https://github.com/EdwardRaff/pyLZJD/issues/9) · [3](https://github.com/EdwardRaff/pyLZJD/issues/8)

### ssdeep

**classical-method** · by ssdeep-project (original author Jesse Kornblum) · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser · licence: GPL-2.0 · released 2017 · maintained

- **What it does:** Context-triggered piecewise hashing: splits a file at content-defined boundaries, hashes the pieces, and compares two digests to give a 0 to 100 match score.
- **Good at:** Spotting files that differ by small insertions, deletions or header and footer changes; digests are tiny and the tool is everywhere.
- **Weak at:** Poor when changes are spread through the file or the content is restructured; small files and compressed or packed content give weak digests. Score is not a distance metric.
- **What people say:** A well-known issue shows two text files that are more than 70 percent identical scoring zero; the maintainer says the algorithm is a hash, not structure-aware, and to normalise text first. A maintainer also discussed a Rust rewrite because portability of the C code is hard.
- **Links:** [Repo](https://github.com/ssdeep-project/ssdeep)
- **Discussion:** [1](https://github.com/ssdeep-project/ssdeep/issues/9) · [2](https://github.com/ssdeep-project/ssdeep/issues/35)
- **Popularity:** 805 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=7522636) · [2](https://news.ycombinator.com/item?id=45357816) · [3](https://news.ycombinator.com/item?id=49624344)

### TLSH

**classical-method** · by Trend Micro (now community maintained) · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 OR BSD-3-Clause (dual, choose one) · released 2013-10 · maintained

- **What it does:** Locality-sensitive hash producing a 35-byte digest (72 characters with the T1 prefix) and a real distance between digests, so you can threshold and cluster.
- **Good at:** Binary and malware similarity with a proper distance; adopted by VirusTotal and MalwareBazaar; works from 50 bytes of input with enough variation.
- **Weak at:** Needs input with enough byte variety (identical bytes yield no hash); version 5 changed the default digest to include a T1 prefix, which broke callers of the shared library.
- **What people say:** A Debian packager reported an ABI break from the new T1 default and asked for a revert release; the maintainer agreed to cut two releases. A JavaScript port needs 512 bytes against Python's 50 and is not maintained.
- **Links:** [Repo](https://github.com/trendmicro/tlsh)
- **Discussion:** [1](https://github.com/trendmicro/tlsh/issues/162) · [2](https://github.com/trendmicro/tlsh/issues/132)
- **Popularity:** 864 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42594905) · [2](https://github.com/trendmicro/tlsh/issues/94) · [3](https://github.com/trendmicro/tlsh/issues/150)

### impfuzzy

**classical-method** · by JPCERT/CC · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released 2017-09 · stale

- **What it does:** Fuzzy hash computed over the import API list of a PE file, so related malware with the same imports clusters even if the code bytes differ.
- **Good at:** Grouping PE malware by import behaviour; complements byte-level hashes.
- **Weak at:** PE only; packed samples expose only the packer imports. Last push 2022.
- **Links:** [Repo](https://github.com/JPCERTCC/impfuzzy)
- **Popularity:** 91 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://github.com/JPCERTCC/impfuzzy/issues/1) · [2](https://github.com/JPCERTCC/impfuzzy/issues/4) · [3](https://github.com/JPCERTCC/impfuzzy/issues/2)

### python-ssdeep

**library** · by DinoTools · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2012-07 · stale

- **What it does:** Python wrapper around libfuzzy, the usual way ssdeep is called from analysis scripts.
- **Good at:** Simple hash and compare API for pipelines.
- **Weak at:** Last push December 2021; builds against a system libfuzzy and can be awkward to install on newer Python versions.
- **Links:** [Repo](https://github.com/DinoTools/python-ssdeep)
- **Popularity:** 153 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/DinoTools/python-ssdeep/issues/66) · [2](https://github.com/DinoTools/python-ssdeep/issues/64) · [3](https://github.com/DinoTools/python-ssdeep/issues/49) · [4](https://github.com/DinoTools/python-ssdeep/issues/38)

### sdhash

**classical-method** · by Vassil Roussev and community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2013-10 · stale

- **What it does:** Similarity digest that selects statistically improbable features from a file and stores them in Bloom filters, aimed at forensic corpus search.
- **Good at:** Finding shared content (embedded objects, fragments) across large evidence sets.
- **Weak at:** Last push 2020; digests are larger than ssdeep or TLSH and tooling is less maintained.
- **Links:** [Repo](https://github.com/sdhash/sdhash)
- **Popularity:** 178 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/sdhash/sdhash/issues/2) · [2](https://github.com/sdhash/sdhash/issues/5) · [3](https://github.com/sdhash/sdhash/issues/17) · [4](https://github.com/sdhash/sdhash/issues/4) · [5](https://news.ycombinator.com/item?id=36184119)

### simhash-py

**library** · by Moz (seomoz) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2012-06 · stale

- **What it does:** Simhash implementation with a fast near-duplicate lookup structure.
- **Good at:** Quick Hamming-distance near-duplicate lookup for text and feature bags.
- **Weak at:** Last push 2023; not designed for binary files.
- **What people say:** One thread reports an import failure after installing simhash-py directly from its GitHub repository.
- **Links:** [Repo](https://github.com/seomoz/simhash-py)
- **Discussion:** [1](https://stackoverflow.com/questions/46253804)
- **Popularity:** 423 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/seomoz/simhash-py/issues/24) · [2](https://github.com/seomoz/simhash-py/issues/32) · [3](https://github.com/seomoz/simhash-py/pull/27) · [4](https://github.com/seomoz/simhash-py/issues/44)

### telfhash

**classical-method** · by Trend Micro · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-04 · stale

- **What it does:** Symbol hash for ELF files (built on TLSH over the symbol table) for clustering Linux and IoT malware.
- **Good at:** Clustering ELF malware variants where code bytes shift between builds.
- **Weak at:** Stripped or statically linked binaries expose few symbols; last push 2022.
- **Links:** [Repo](https://github.com/trendmicro/telfhash)
- **Popularity:** 117 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “With telfhash, you can cluster ELF files by similarity based on symbols.” [source](https://github.com/trendmicro/telfhash)
- **Discussions that name it:** [1](https://github.com/trendmicro/telfhash/issues/3) · [2](https://github.com/trendmicro/telfhash/issues/10) · [3](https://github.com/trendmicro/telfhash/issues/4)

## Where to watch

- trendmicro/tlsh releases
- ssdeep-project/ssdeep
- VirusTotal and MalwareBazaar API docs for supported hashes
- r/Malware and r/computerforensics
