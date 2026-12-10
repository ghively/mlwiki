# Automated theorem provers and classical proof assistants (Vampire, E, Isabelle, Rocq)

*Family: [Time series, tabular & classic ML](README.md) · 10 entries · maturity: mature · researched 2026-12-02*

Software that proves or checks mathematical and logical statements, either fully automatically (first-order provers, SMT solvers) or interactively with a machine-checked proof (proof assistants).

**Uses:** verifying software and hardware; checking mathematical proofs; solving first-order and SMT queries from other tools; hammer tools that let an assistant call automatic provers; proof search with small neural models in Lean

## State of play

The classical stack is stable and runs on ordinary laptops: Vampire and E for first-order logic, Z3 and cvc5 for SMT, and Isabelle, Rocq (the renamed Coq) and Lean 4 as proof assistants with large libraries (Archive of Formal Proofs, Mathlib). Isabelle2026 appeared in October 2026 and the project lists 4 GB of RAM for small experiments up to 16-32 GB for large projects. The new development is small open neural provers for Lean 4, such as Goedel-Prover-V2-8B, DeepSeek-Prover-V2-7B and Kimina-Prover-Distill-1.7B, which sit on top of Lean and Mathlib. Open problems are scaling proof search, making hammers work for dependent type theories, and keeping neural provers aligned with moving Lean and Mathlib versions.

## What's still missing

Neural provers are tied to specific Lean and Mathlib versions, and there is no open prover for Isabelle or Rocq of comparable popularity.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [cvc5](#cvc5) | classical-method | 0.3 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [DeepSeek-Prover-V2-7B](#deepseek-prover-v2-7b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | DeepSeek Model License (custom; see LICENSE-MODEL in the repo) | maintained |
| [E prover](#e-prover) | classical-method | 0.5 GB | ≤16 GB | cpu | GPL (GNU General Public License) | maintained |
| [Goedel-Prover-V2-8B](#goedel-prover-v2-8b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [Isabelle](#isabelle) | tool-app | 4 GB | ≤16 GB | cpu | free; BSD-style main code base with mixed open-source licences for components | active |
| [Kimina-Prover-Distill-1.7B](#kimina-prover-distill-17b) | neural-model | 2 GB | ≤16 GB | nvidia, apple, cpu, phone | Apache-2.0 | maintained |
| [Lean 4 and Mathlib](#lean-4-and-mathlib) | tool-app | 4 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Rocq (formerly Coq)](#rocq-formerly-coq) | tool-app | 2 GB | ≤16 GB | cpu | LGPL-2.1 | active |
| [Vampire](#vampire) | classical-method | 0.5 GB | ≤16 GB | cpu | BSD-3-Clause | active |
| [Z3](#z3) | classical-method | 0.2 GB | ≤16 GB | cpu, browser | MIT | active |

## Entries

### cvc5

**classical-method** · by cvc5 team · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2021 · active

- **What it does:** An open SMT solver, fifth in the CVC family, usable as a standalone binary or a library with Python and Java APIs.
- **Good at:** Strings, quantifiers and proof production; frequently used inside proof assistants.
- **Weak at:** Fewer ready-made integrations than Z3.
- **What people say:** Comparisons with Z3 are mixed. One software verification user finds Z3 consistently but noticeably better than cvc5 on their problems, while a logic designer says Z3 struggles with larger problems and cvc5 does much better on complex ones. Another commenter suggests cvc5 is less popular mainly because few people mention it.
- **Links:** [Repo](https://github.com/cvc5/cvc5)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47816313) · [2](https://news.ycombinator.com/item?id=47815522) · [3](https://news.ycombinator.com/item?id=47821602)
- **Popularity:** 1,415 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49565872) · [2](https://news.ycombinator.com/item?id=47819594)

### DeepSeek-Prover-V2-7B

**neural-model** · by DeepSeek · 7B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: DeepSeek Model License (custom; see LICENSE-MODEL in the repo) · released 2025-04 · maintained

- **What it does:** A 7B model built on DeepSeek-Prover-V1.5-Base for formal theorem proving in Lean 4, with up to 32K context. A 671B sibling exists but is far too large for this catalog.
- **Good at:** Completing Lean 4 proofs from a theorem statement that imports Mathlib.
- **Weak at:** Custom licence; older than the newer 8B Goedel model and tied to Lean 4 conventions.
- **What people say:** A user asked whether the model can be installed through Ollama. Another reported a config file error when running the demo code from the model card. A third reported that the appendix proof of Putnam 2005 A4 does not hold up.
- **Links:** [Hugging Face](https://hf.co/deepseek-ai/DeepSeek-Prover-V2-7B) · [Repo](https://github.com/deepseek-ai/DeepSeek-Prover-V2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43852517) · [2](https://github.com/deepseek-ai/DeepSeek-Prover-V2/issues/10) · [3](https://github.com/deepseek-ai/DeepSeek-Prover-V2/issues/5)
- **Popularity:** 1,333 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce DeepSeek-Prover-V2, an open-source large language model designed for formal theorem proving in Lean 4, with initialization data collected through a recursive theorem proving pipeline powered by DeepSeek-V3.” [source](https://github.com/deepseek-ai/DeepSeek-Prover-V2)

### E prover

**classical-method** · by Stephan Schulz and contributors · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL (GNU General Public License) · released unknown · maintained

- **What it does:** An equational theorem prover for first-order logic with equality, with an optional monomorphic higher-order build. Has automatic modes, strategy scheduling over multiple cores, and proof objects that can be checked.
- **Good at:** Equational reasoning and dependable proof output; often combined with other provers.
- **Weak at:** Copyleft licence; interface is aimed at specialists.
- **Research note (no link, unverified):** The README describes version 3.5 and a single main maintainer.
- **Links:** [Repo](https://github.com/eprover/eprover) · [Home](https://eprover.org)
- **Popularity:** 176 GitHub stars
- **Discussions that name it:** [1](https://github.com/eprover/eprover/pull/25)

### Goedel-Prover-V2-8B

**neural-model** · by Goedel-LM · 8B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-08 · maintained

- **What it does:** A Qwen3-8B fine-tune that writes Lean 4 proofs, with a self-correction pipeline that feeds Lean compiler errors back to the model.
- **Good at:** Proof search in Lean 4 on formal competition-style statements, on a single consumer GPU when quantized.
- **Weak at:** Tied to a specific Lean 4 and Mathlib version for the provided pipeline; not a general chat model.
- **What people say:** Users ask for the inference settings behind the reported miniF2F pass@32 results, including for the 8B model. One user hit a missing-tensor error when loading the 32B checkpoint with transformers.
- **Links:** [Hugging Face](https://hf.co/Goedel-LM/Goedel-Prover-V2-8B) · [Repo](https://github.com/Goedel-LM/Goedel-Prover-V2) · [Paper](https://arxiv.org/abs/2508.03613)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-8B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-8b)
- **Discussion:** [1](https://github.com/Goedel-LM/Goedel-Prover-V2/issues/8) · [2](https://github.com/Goedel-LM/Goedel-Prover-V2/issues/4)
- **Popularity:** 202 GitHub stars

### Isabelle

**tool-app** · by University of Cambridge, TU Munich and contributors · needs about 4 GB of memory (estimate) · runs on cpu · licence: free; BSD-style main code base with mixed open-source licences for components · released 2026-10 · active

- **What it does:** A generic proof assistant (mostly used with higher-order logic) with jEdit and VSCode front-ends, the Sledgehammer tool that calls outside automatic provers, and the Archive of Formal Proofs. Isabelle2026 is the current release.
- **Good at:** Large verification projects and readable structured proofs; Sledgehammer saves a lot of manual work.
- **Weak at:** Heavy on memory for large developments; the project lists 16-32 GB for large projects.
- **Research note (no link, unverified):** The project page lists 4 GB and 2 cores for small experiments and notes the 2026 release improved Sledgehammer and the VSCode GUI.
- **Links:** [Home](https://isabelle.in.tum.de/)

### Kimina-Prover-Distill-1.7B

**neural-model** · by Project Numina · 1.7B params · needs about 2 GB of memory (estimate) · runs on nvidia, apple, cpu, phone · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** A small Lean 4 proving model distilled onto Qwen3-1.7B.
- **Good at:** The smallest practical open Lean prover; runs on modest hardware.
- **Weak at:** Much less capable than the 7-8B provers on hard statements.
- **Research note (no link, unverified):** Over 100k downloads on Hugging Face and a hosted demo Space.
- **Links:** [Hugging Face](https://hf.co/project-numina/Kimina-Prover-Distill-1.7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)

### Lean 4 and Mathlib

**tool-app** · by Lean FRO and leanprover-community · needs about 4 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2021 · active

- **What it does:** Lean 4 is both a programming language and a theorem prover; Mathlib is its large community-maintained mathematics library. Together they are the base that most new neural provers target.
- **Good at:** Fast-growing community, a huge math library, and good editor support.
- **Weak at:** Mathlib builds and cache downloads are large, and version churn means tools pinned to one Lean version can break.
- **What people say:** Mathlib's maintainers coordinate on Zulip and the repo shows thousands of open pull requests, reflecting a very active library.
- **Links:** [Repo](https://github.com/leanprover/lean4)
- **Discussion:** [1](https://github.com/leanprover-community/mathlib4)
- **Popularity:** 10,612 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38066476) · [2](https://news.ycombinator.com/item?id=44945967) · [3](https://news.ycombinator.com/item?id=44148298)

### Rocq (formerly Coq)

**tool-app** · by Rocq Consortium and community · needs about 2 GB of memory (estimate) · runs on cpu · licence: LGPL-2.1 · released unknown · active

- **What it does:** An interactive proof assistant based on dependent type theory that lets you write definitions, programs and machine-checked proofs. Now hosted under the rocq-prover organisation after the rename from Coq.
- **Good at:** Verified programs and compilers, and a long record of large formalisations.
- **Weak at:** Version upgrades bring incompatibilities (the project keeps a Recent changes chapter) and the learning curve is steep.
- **What people say:** The Rocq forum has hundreds of Using Rocq topics and an active announcements category. The GitHub repo shows about 1.9k open issues.
- **Links:** [Repo](https://github.com/rocq-prover/rocq) · [Home](https://rocq-prover.org)
- **Discussion:** [1](https://discourse.rocq-prover.org/)
- **Popularity:** 5,690 GitHub stars · licence on record: LGPL-2.1
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50701256) · [2](https://news.ycombinator.com/item?id=50703849) · [3](https://news.ycombinator.com/item?id=50699844)

### Vampire

**classical-method** · by vprover community · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released unknown · active

- **What it does:** A first-order automated theorem prover taking TPTP input, with portfolio modes of many strategies, optional SMT support through Z3, and quantifier-elimination helpers.
- **Good at:** Hard first-order problems with equality; used as a back-end by proof assistants.
- **Weak at:** Configuration is complex; options are numerous. The issue tracker has a batch of memory-leak and edge-case crash reports and one soundness bug report about integer conversion.
- **What people say:** The open issue list is dominated by memory cleanup, assertion failures on odd SMT-LIB/TPTP input, and a reported soundness bug (#940) in an integer-handling feature.
- **Links:** [Repo](https://github.com/vprover/vampire)
- **Discussion:** [1](https://github.com/vprover/vampire/issues) · [2](https://github.com/vprover/vampire/issues/940)
- **Popularity:** 456 GitHub stars
- **Discussions that name it:** [1](https://github.com/vprover/vampire/pull/431) · [2](https://github.com/vprover/vampire/pull/546)

### Z3

**classical-method** · by Microsoft Research · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: MIT · released 2008 · active

- **What it does:** An SMT solver taking SMT-LIB2 with bindings for Python, C/C++, .NET, Java, Go, OCaml and WebAssembly. Widely embedded in verification and testing tools.
- **Good at:** Quickly deciding satisfiability of mixed arithmetic, bit-vector and array constraints; easy pip install.
- **Weak at:** Quantified problems can be unpredictable; not a proof assistant.
- **Research note (no link, unverified):** Active repo with many CI badges.
- **Links:** [Repo](https://github.com/Z3Prover/z3)
- **Popularity:** 13,038 GitHub stars

## Where to watch

- discourse.rocq-prover.org
- leanprover.zulipchat.com
- github.com/leanprover-community/mathlib4
- github.com/vprover/vampire
- Goedel-LM and project-numina on Hugging Face
