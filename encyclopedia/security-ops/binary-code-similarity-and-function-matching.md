# Binary code similarity and function matching

*Family: [Security & ops](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-02*

Compares compiled functions or whole binaries across compilers, optimisation levels or architectures to find the same or related code, either with learned embeddings or with classical graph matching.

**Uses:** Diff two versions of a binary to find patched functions; Search a corpus for a known vulnerable function; Detect reused library code in firmware; Cluster malware by shared functions

## State of play

The workhorse tools are still classical: BinDiff, Diaphora and Ghidra's own BSim and version tracking match functions by graph and feature heuristics and are what practitioners actually run. Learned models are mostly research releases: jTrans (jump-aware transformer), PalmTree, SAFE, Trex, HermesSim, and newer assembly language models like CLAP and Nova that try to generalise across architectures. Several of these need IDA Pro for feature extraction, which limits open use, and weights are often hosted on a lab server rather than the Hub. Cisco Talos published a benchmark framework that re-implements many earlier models for fair comparison. Open problems are cross-architecture generalisation, obfuscation and keeping models current as compilers change.

## What's still missing

No pretrained, maintained, cross-architecture function-embedding model with permissive weights that works without IDA Pro; BinaryAI-style hosted services are API-only and excluded.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BinDiff and BinExport](#bindiff-and-binexport) | tool-app | 2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Cisco Talos binary_function_similarity](#cisco-talos-binary_function_similarity) | library | 8 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [CLAP (clap-asm and clap-text)](#clap-clap-asm-and-clap-text) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Diaphora and diaphora-ml](#diaphora-and-diaphora-ml) | tool-app | 2 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [Ghidra BSim and Version Tracking](#ghidra-bsim-and-version-tracking) | tool-app | 4 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [ghidriff](#ghidriff) | tool-app | 4 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [jTrans](#jtrans) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [Nova (assembly LLM)](#nova-assembly-llm) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | BSD-3-Clause-Clear | maintained |
| [asm2vec (unofficial implementations)](#asm2vec-unofficial-implementations) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT (asm2vec-pytorch); Lancern repo has no declared licence | stale |
| [HermesSim](#hermessim) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | not declared in repo metadata | stale |
| [PalmTree](#palmtree) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |
| [SAFE (Self-Attentive Function Embeddings)](#safe-self-attentive-function-embeddings) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | none declared | stale |
| [Trex](#trex) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### BinDiff and BinExport

**tool-app** · by Google · needs about 2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023-09 (open-source repo) · active

- **What it does:** Matches functions and basic blocks between two disassemblies using call-graph and control-flow heuristics; BinExport dumps IDA, Ghidra or Binary Ninja analysis to a portable format.
- **Good at:** Patch diffing and version comparison; the standard classical tool with open code since the repo moved public.
- **Weak at:** Needs a disassembler to produce exports; heuristics fail under heavy obfuscation or inlining.
- **Research note (no link, unverified):** Community effort has gone into building BinDiff for newer IDA 9 releases through GitHub Actions, showing demand outside Google's own builds.
- **Links:** [Repo](https://github.com/google/bindiff)
- **Popularity:** 3,258 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=11322416) · [2](https://github.com/google/bindiff/issues/34) · [3](https://github.com/google/bindiff/issues/88) · [4](https://github.com/google/bindiff/issues/50)

### Cisco Talos binary_function_similarity

**library** · by Cisco Talos · n/a (benchmark harness) params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-02 · maintained

- **What it does:** Reference implementation and benchmark framework that re-runs many published BCSD models (graph networks, SAFE, asm2vec style and others) on common datasets for comparison.
- **Good at:** Fair side-by-side comparison and a way to reproduce several older models in one place.
- **Weak at:** Heavy Docker-based pipeline and IDA-dependent preprocessing; last push mid-2024.
- **Links:** [Repo](https://github.com/Cisco-Talos/binary_function_similarity)
- **Popularity:** 319 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Cisco-Talos/binary_function_similarity/issues/61) · [2](https://github.com/Cisco-Talos/binary_function_similarity/issues/15) · [3](https://github.com/Cisco-Talos/binary_function_similarity/issues/42) · [4](https://github.com/Cisco-Talos/binary_function_similarity/issues/14) · [5](https://github.com/Cisco-Talos/binary_function_similarity/issues/13)

### CLAP (clap-asm and clap-text)

**neural-model** · by hustcw · 112M (asm encoder) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2024-02 · maintained

- **What it does:** Contrastive assembly and natural-language encoder pair that embeds binary functions and text descriptions in one space, enabling zero-shot labelling such as sorting algorithm, malware family or crypto routine.
- **Good at:** Few-shot and zero-shot classification of functions with text prompts; weights are on the Hub.
- **Weak at:** Research release; GPU recommended; coverage limited to the architectures and compilers in its training data.
- **What people say:** A user found that CLAP's classification leans heavily on the label strings in the assembly annotations: swapping a comment label to another routine name shifted the result strongly toward that text, which they considered unreasonable.
- **Links:** [Hugging Face](https://huggingface.co/hustcw/clap-asm) · [Repo](https://github.com/Hustcw/CLAP) · [Paper](https://arxiv.org/abs/2402.16928)
- **Discussion:** [1](https://github.com/Hustcw/CLAP/issues/2)
- **Popularity:** 77 GitHub stars · 22 Hugging Face likes · 198 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “CLAP (Contrastive Language-Assembly Pre-training) is a framework that learns binary code representations through natural language supervision.” [source](https://huggingface.co/hustcw/clap-asm)
- **Discussions that name it:** [1](https://github.com/Hustcw/CLAP/issues/5) · [2](https://github.com/Hustcw/CLAP/issues/3) · [3](https://github.com/Hustcw/CLAP/issues/7)

### Diaphora and diaphora-ml

**tool-app** · by Joxean Koret · needs about 2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2015-03 · active

- **What it does:** Program-diffing tool with many matching heuristics and a database of results; a companion repo adds machine-learning tools and datasets.
- **Good at:** Free and powerful diffing with IDA, Ghidra and radare2 ports; large rule set of matchers.
- **Weak at:** AGPL licence matters for commercial reuse; ML companion is small.
- **Research note (no link, unverified):** Commonly named alongside BinDiff as the free alternative.
- **Links:** [Repo](https://github.com/joxeankoret/diaphora)
- **Popularity:** 4,485 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/joxeankoret/diaphora/issues/270) · [2](https://github.com/joxeankoret/diaphora/issues/40) · [3](https://github.com/joxeankoret/diaphora/issues/29) · [4](https://github.com/joxeankoret/diaphora/issues/105)

### Ghidra BSim and Version Tracking

**tool-app** · by NSA · needs about 4 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019-03 · active

- **What it does:** Built-in Ghidra features that index functions into a database with feature vectors (BSim) and correlate two programs (Version Tracking).
- **Good at:** Large-scale function search over a firmware or malware corpus inside a free reverse-engineering suite.
- **Weak at:** Setup of a BSim database server is nontrivial; heuristic, not learned.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/NationalSecurityAgency/ghidra)
- **Popularity:** 101,995 GitHub stars · licence on record: Apache-2.0

### ghidriff

**tool-app** · by clearbluejar · needs about 4 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2022-08 · active

- **What it does:** Command-line Ghidra binary diffing engine that writes readable diff reports, used for patch-Tuesday style analysis.
- **Good at:** Scriptable, headless diffing with markdown output.
- **Weak at:** Needs Ghidra and a JVM; function matching is heuristic.
- **Links:** [Repo](https://github.com/clearbluejar/ghidriff)
- **Popularity:** 829 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The heavy lifting of the binary analysis is done by Ghidra and the diffing is possible via Ghidra's Program API. ghidriff provides a diffing workflow, function matching, and resulting markdown and HTML diff output.” [source](https://github.com/clearbluejar/ghidriff)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Its primary use case is patch diffing.” [source](https://github.com/clearbluejar/ghidriff)
- **Discussions that name it:** [1](https://github.com/clearbluejar/ghidriff/issues/65) · [2](https://github.com/clearbluejar/ghidriff/issues/97)

### jTrans

**neural-model** · by vul337 (Zhejiang University and partners) · BERT-style (size not stated in README) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022-05 · maintained

- **What it does:** Transformer that encodes assembly functions with jump targets modelled in the position embeddings, producing vectors for similarity search; paired with the BinaryCorp dataset.
- **Good at:** Compiler and optimisation-level robust function search on x86; the best-known open baseline for transformer BCSD.
- **Weak at:** Feature extraction needs IDA Pro 7.5 or newer; weights and data are on a lab file server (a mirror was requested when it returned HTTP 502); pretraining code was never released despite repeated requests.
- **What people say:** Users have repeatedly asked in the issues for the pretraining code and a cross-architecture model; the authors promised both but the pretraining code is still missing.
- **Links:** [Repo](https://github.com/vul337/jTrans) · [Paper](https://arxiv.org/pdf/2205.12713.pdf)
- **Discussion:** [1](https://github.com/vul337/jTrans/issues/3)
- **Popularity:** 198 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This repo is the official code of jTrans: Jump-Aware Transformer for Binary Code Similarity Detection.” [source](https://github.com/vul337/jTrans)
- **Discussions that name it:** [1](https://github.com/vul337/jTrans/issues/23) · [2](https://github.com/vul337/jTrans/issues/34)

### Nova (assembly LLM)

**neural-model** · by Purdue and collaborators (lt-asset) · 1.3B and 6.7B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: BSD-3-Clause-Clear · released 2024-01 · maintained

- **What it does:** Generative language model for assembly with hierarchical attention and contrastive training across optimisation levels; used for decompilation and for binary similarity.
- **Good at:** Handling optimised assembly where plain code LLMs struggle; one model for generation and understanding.
- **Weak at:** Research artifact with limited tooling; Hub downloads are in the low hundreds.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/lt-asset/nova-1.3b) · [Repo](https://github.com/lt-asset/nova)
- **Popularity:** 4 GitHub stars · 6 Hugging Face likes · 94 recent downloads · licence on record: bsd-3-clause-clear

### asm2vec (unofficial implementations)

**neural-model** · by community (oalieno, Lancern) · n/a (small embedding model) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT (asm2vec-pytorch); Lancern repo has no declared licence · released 2019-08 · stale

- **What it does:** Implementations of the asm2vec paper that learn a vector per function from instruction sequences using a paragraph-vector style model.
- **Good at:** Light and trainable on your own binaries without a GPU.
- **Weak at:** Unofficial; no pretrained general model; earlier-generation accuracy.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/oalieno/asm2vec-pytorch)
- **Popularity:** 85 GitHub stars · licence on record: MIT

### HermesSim

**neural-model** · by NSSL-SJTU · graph network (size not stated) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: not declared in repo metadata · released 2023-10 · stale

- **What it does:** Uses a semantics-oriented graph representation of functions with a graph network for similarity detection (USENIX Security 2024).
- **Good at:** Strong research baseline using a graph rather than a token sequence.
- **Weak at:** Artifact repo; licence unclear; last push December 2024.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/NSSL-SJTU/HermesSim)
- **Popularity:** 89 GitHub stars

### PalmTree

**neural-model** · by community (palmtreemodel) · BERT-style (size not stated) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-09 · stale

- **What it does:** Pretrained assembly instruction embedding model trained with three self-supervised tasks, used as a feature extractor for downstream function similarity.
- **Good at:** Instruction-level embeddings you can feed to your own classifier or graph network.
- **Weak at:** Instruction embeddings only; last push January 2024; later transformers beat it on function search.
- **Links:** [Repo](https://github.com/palmtreemodel/PalmTree)
- **Popularity:** 150 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/palmtreemodel/PalmTree/issues/5) · [2](https://github.com/palmtreemodel/PalmTree/issues/3) · [3](https://github.com/palmtreemodel/PalmTree/issues/4)

### SAFE (Self-Attentive Function Embeddings)

**neural-model** · by gadiluna · small RNN with self-attention (size not stated) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: none declared · released 2018-11 · stale

- **What it does:** Embeds disassembled functions with an instruction2vec model and a self-attentive RNN for cross-architecture similarity.
- **Good at:** Early, small and cheap to run; still used as a baseline.
- **Weak at:** No licence declared in the repo; last push 2023; superseded by transformer models.
- **Links:** [Repo](https://github.com/gadiluna/SAFE)
- **Popularity:** 177 GitHub stars
- **Discussions that name it:** [1](https://github.com/gadiluna/SAFE/issues/2)

### Trex

**neural-model** · by CUMLSec (Columbia and collaborators) · transformer (size not stated) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-12 · stale

- **What it does:** Transfer-learning transformer over micro-traces of assembly functions for cross-architecture and cross-optimisation similarity.
- **Good at:** Uses execution-like micro-traces, which helps across architectures.
- **Weak at:** Last push October 2024; research code with heavy preprocessing.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/CUMLSec/trex)
- **Popularity:** 107 GitHub stars · licence on record: MIT

## Where to watch

- vul337, hustcw and lt-asset GitHub orgs
- Cisco-Talos and google GitHub orgs
- USENIX Security, NDSS and CCS binary analysis papers
- r/ReverseEngineering
