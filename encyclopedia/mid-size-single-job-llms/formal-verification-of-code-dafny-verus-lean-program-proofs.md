# Formal verification of code (Dafny, Verus, Lean program proofs)

*Family: [Mid-size single-job LLMs](README.md) · 14 entries · maturity: early · researched 2026-12-02*

Models and verifiers that write or repair the annotations, specifications and proofs a program verifier needs, so a program is machine-checked as correct rather than just tested.

**Uses:** Add loop invariants and assertions so Dafny verifies an existing method; Generate Dafny or Verus code together with a proof; Prove Lean 4 statements about a program; Check a Lean proof attempt with a local server

## State of play

The verifiers themselves (Dafny, Verus, Lean 4 with Z3 or the kernel) are mature, MIT or Apache licensed and run on any CPU. The model side is early: there is a small Dafny line (Re:Form, 0.5B to 14B), research code for Verus (AlphaVerus, and Microsoft AutoVerus which as published needs a hosted API), and a larger set of Lean provers (DeepSeek-Prover-V2, Goedel-Prover-V2, Kimina-Prover, BFS-Prover) that are trained mainly on competition maths rather than program proofs. The Verina benchmark of 189 Lean coding tasks found proof generation the hard part, which matches the thin open model supply. In practice people drive a verifier loop with a general coder model and let the verifier reject bad output; a Hacker News thread on a small SAT solver proved in Dafny with LLMs shows both the promise and the joke that you must still check the theorem statements yourself. Open problems are end-to-end Verus proof generation with local models and Lean program-proof models trained on code instead of maths.

## What's still missing

No open model that writes Verus proofs end to end with local weights, no Lean model trained on program proofs instead of competition maths, and the Microsoft AutoVerus tooling as published depends on a hosted API.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [BFS-Prover-V2-7B](#bfs-prover-v2-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [CBMC and ESBMC (bounded model checkers)](#cbmc-and-esbmc-bounded-model-checkers) | classical-method | 1 GB | ≤16 GB | cpu | BSD-style (CBMC); mixed, see repo licence (ESBMC) | active |
| [Dafny (language and verifier)](#dafny-language-and-verifier) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [Dafny GRPO fine-tunes of Qwen2.5-Coder (0.5B, 1.5B)](#dafny-grpo-fine-tunes-of-qwen25-coder-05b-15b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | cc-by-nc-4.0 (non-commercial) | active |
| [DeepSeek-Prover-V2-7B](#deepseek-prover-v2-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | DeepSeek Model License (code MIT) | maintained |
| [Goedel-Prover-V2-8B](#goedel-prover-v2-8b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Kimina-Prover-Distill (0.6B, 1.7B, 8B) and Kimina Lean Server](#kimina-prover-distill-06b-17b-8b-and-kimina-lean-server) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (models), MIT (server) | maintained |
| [Lean 4 (with Mathlib)](#lean-4-with-mathlib) | library | 2 GB | ≤16 GB | cpu, apple, nvidia, amd | Apache-2.0 | active |
| [Lean Copilot](#lean-copilot) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [Re:Form (Dafny SFT and RL models)](#reform-dafny-sft-and-rl-models) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT | maintained |
| [Verus (verified Rust)](#verus-verified-rust) | library | 1 GB | ≤16 GB | cpu | MIT | active |
| [AlphaVerus](#alphaverus) | library | ? | ? | nvidia, cpu | not stated in the repo | stale |
| [dafny-annotator](#dafny-annotator) | library | 8 GB | ≤16 GB | nvidia | MIT | stale |
| [LeanDojo ReProver (ByT5-small tactic generator)](#leandojo-reprover-byt5-small-tactic-generator) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | superseded |

## Entries

### BFS-Prover-V2-7B

**neural-model** · by ByteDance Seed · 7B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** A step-by-step tactic model for Lean 4 meant to be driven by best-first tree search against the Lean checker, on a Qwen2.5-Math-7B base.
- **Good at:** Search-based proving where each step is verified.
- **Weak at:** Needs the search harness, not a drop-in chat model; maths-focused.
- **Research note (no link, unverified):** No discussion found.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/BFS-Prover-V2-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Math-7B](https://huggingface.co/Qwen/Qwen2.5-Math-7B)
- **Popularity:** 7 Hugging Face likes · 2,819 recent downloads · licence on record: apache-2.0

### CBMC and ESBMC (bounded model checkers)

**classical-method** · by Diffblue / ESBMC community · needs about 1 GB of memory (estimate) · runs on cpu · licence: BSD-style (CBMC); mixed, see repo licence (ESBMC) · released 2016 · active

- **What it does:** Non-neural checkers that search C/C++ programs for assertion failures and memory errors up to a bound; frequently used as the oracle in LLM-plus-verifier research on C code.
- **Good at:** Push-button checking of C code with no annotations.
- **Weak at:** Bounded: proves safety only up to the unrolling depth; loops need care.
- **What people say:** Commenters use CBMC for C and ESBMC for C++ or for full formal proofs, after limiting loop counts and recursion depth and adding verifier-only ifdefs. One says ESBMC was better than CBMC on 8 and 16-bit firmware, though its libraries needed fixing. Another notes ESBMC is a fork of CBMC that uses the clang front end.
- **Links:** [Repo](https://github.com/diffblue/cbmc) · [Home](http://esbmc.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48903831) · [2](https://news.ycombinator.com/item?id=46301654) · [3](https://news.ycombinator.com/item?id=42013981) · [4](https://news.ycombinator.com/item?id=40258698) · [5](https://news.ycombinator.com/item?id=49681367)
- **Popularity:** 1,190 GitHub stars

### Dafny (language and verifier)

**library** · by Microsoft / Dafny community · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2009 · active

- **What it does:** A verification-aware language that checks code against pre- and post-conditions with the Z3 solver and compiles to several targets; the checker every Dafny model above relies on.
- **Good at:** Fast, deterministic verification of small programs on a laptop CPU, with a strong IDE and language server.
- **Weak at:** Verification can need hand-written helper lemmas and annotations, which is exactly the gap LLMs try to fill.
- **What people say:** Long-running GitHub issues cover hangs when Z3 cannot be run and high idle CPU and RAM use in the language server.
- **Links:** [Repo](https://github.com/dafny-lang/dafny) · [Home](https://dafny.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46907643)
- **Popularity:** 3,666 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9882834) · [2](https://news.ycombinator.com/item?id=9881882) · [3](https://github.com/dafny-lang/dafny/issues/5486) · [4](https://github.com/dafny-lang/dafny/issues/5640)

### Dafny GRPO fine-tunes of Qwen2.5-Coder (0.5B, 1.5B)

**neural-model** · by ThuraAung1601 (individual researcher) · 0.5B / 1.5B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: cc-by-nc-4.0 (non-commercial) · released 2026-10 · active

- **What it does:** A set of task-specific Dafny models (hint generation, loop-invariant generation, multitask) built on Qwen2.5-Coder with GRPO on the Re:Form recipe.
- **Good at:** Single-purpose helpers for invariant or hint generation that run on CPU.
- **Weak at:** Non-commercial licence; no model cards or write-up found.
- **Research note (no link, unverified):** No threads found.
- **Links:** [Hugging Face](https://huggingface.co/ThuraAung1601/Qwen2.5-Coder-0.5B-Instruct_reform-dafny-hint-gen-alldata_GRPO)
- **Family** (as declared on Hugging Face): adapter on [Qwen/Qwen2.5-Coder-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct)
- **Popularity:** 28 recent downloads · licence on record: cc-by-nc-4.0

### DeepSeek-Prover-V2-7B

**neural-model** · by DeepSeek · 7B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: DeepSeek Model License (code MIT) · released 2025-04 · maintained

- **What it does:** A Lean 4 prover that writes full proofs from a formal statement, distilled from the 671B version, with GGUF quants.
- **Good at:** Whole-proof generation for competition-style statements on a 16 GB card.
- **Weak at:** Trained on maths rather than program verification.
- **What people say:** A GitHub issue reports that a user could not reproduce the paper's non-chain-of-thought and chain-of-thought numbers and asks for exact inference settings.
- **Links:** [Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B) · [Repo](https://github.com/deepseek-ai/DeepSeek-Prover-V2)
- **Discussion:** [1](https://github.com/deepseek-ai/DeepSeek-Prover-V2/issues/8)
- **Popularity:** 1,333 GitHub stars · 150 Hugging Face likes · 8,477 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce DeepSeek-Prover-V2, an open-source large language model designed for formal theorem proving in Lean 4, with initialization data collected through a recursive theorem proving pipeline powered by DeepSeek-V3.” [source](https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43852517) · [2](https://github.com/deepseek-ai/DeepSeek-Prover-V2/issues/10) · [3](https://github.com/deepseek-ai/DeepSeek-Prover-V2/issues/5)

### Goedel-Prover-V2-8B

**neural-model** · by Princeton Goedel-LM · 8B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** A Qwen3-8B Lean 4 prover trained with self-correction using compiler feedback; GGUF builds are widely downloaded.
- **Good at:** Lean proof generation with a permissive licence.
- **Weak at:** Maths-focused; users ask for evaluation parameters and tool use.
- **What people say:** GitHub issues ask for miniF2F evaluation parameters, training scripts and tool use.
- **Links:** [Hugging Face](https://huggingface.co/Goedel-LM/Goedel-Prover-V2-8B) · [Repo](https://github.com/Goedel-LM/Goedel-Prover-V2)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)
- **Discussion:** [1](https://github.com/Goedel-LM/Goedel-Prover-V2/issues/8)
- **Popularity:** 202 GitHub stars · 29 Hugging Face likes · 7,922 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Goedel-LM/Goedel-Prover-V2/issues/4)

### Kimina-Prover-Distill (0.6B, 1.7B, 8B) and Kimina Lean Server

**neural-model** · by Project Numina / Moonshot · 0.6B / 1.7B / 8B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (models), MIT (server) · released 2025-07 · maintained

- **What it does:** Distilled Lean 4 provers from Qwen3 bases, usable at very small sizes, with a Lean checking server and client that lets you verify proofs in batches.
- **Good at:** Sub-2B provers for a laptop plus an open way to batch-check Lean code.
- **Weak at:** Server users report time-outs and memory growth under heavy loads.
- **What people say:** GitHub issues describe about 8 percent server errors and request time-outs despite idle CPU, plus a possible memory leak.
- **Links:** [Hugging Face](https://huggingface.co/project-numina/Kimina-Prover-Distill-1.7B) · [Repo](https://github.com/project-numina/kimina-lean-server)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)
- **Discussion:** [1](https://github.com/project-numina/kimina-lean-server/issues/58) · [2](https://github.com/project-numina/kimina-lean-server/issues/25)
- **Popularity:** 220 GitHub stars · 7 Hugging Face likes · 3,000 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/project-numina/kimina-lean-server/issues/55)

### Lean 4 (with Mathlib)

**library** · by Lean FRO / Lean community · needs about 2 GB of memory (estimate) · runs on cpu, apple, nvidia, amd · licence: Apache-2.0 · released 2018 · active

- **What it does:** A theorem prover and programming language; a small trusted kernel checks every proof, so it is the referee for Lean program-proof and prover models.
- **Good at:** Absolute certainty about a checked proof; both code and proofs live in the same language.
- **Weak at:** Steep learning curve; Mathlib is maths-heavy, with little code-verification library coverage.
- **What people say:** Hacker News readers note a prover that checks your theorem statement is not the same as a correct specification, so reading the statements still matters.
- **Links:** [Repo](https://github.com/leanprover/lean4) · [Home](https://lean-lang.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46907643)
- **Popularity:** 10,612 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50723541) · [2](https://github.com/leanprover/lean4/pull/4904) · [3](https://github.com/leanprover/lean4/pull/7671) · [4](https://github.com/leanprover/lean4/pull/6211) · [5](https://github.com/leanprover/lean4/pull/11257)

### Lean Copilot

**library** · by LeanDojo team · n/a (runs 300M-7B models locally) params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-09 · maintained

- **What it does:** A Lean 4 package that runs a language model inside the editor to suggest tactics, search proofs and select premises, with local models.
- **Good at:** Interactive proof help without a cloud call.
- **Weak at:** Default models are small and maths-trained rather than program-proof trained.
- **What people say:** A GitHub pull request adds support for external models through vLLM, Hugging Face and OpenAI, and its author reports testing current strong LLMs on Lean code to suggest tactics. A commenter points to LeanDojo and the LeanCopilot project as the place to start reading about LLM-assisted Lean proving.
- **Links:** [Repo](https://github.com/lean-dojo/LeanCopilot) · [Home](https://leandojo.org/leancopilot.html)
- **Discussion:** [1](https://github.com/lean-dojo/LeanCopilot/pull/97) · [2](https://news.ycombinator.com/item?id=40134736)
- **Popularity:** 1,354 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Lean Copilot allows large language models (LLMs) to be used natively in Lean for proof automation, e.g., suggesting tactics/premises and searching for proofs.” “The tactic search_proof combines LLM-generated tactics with aesop to search for multi-tactic proofs.” [source](https://github.com/lean-dojo/LeanCopilot)
- **Discussions that name it:** [1](https://github.com/lean-dojo/LeanCopilot/issues/117) · [2](https://github.com/lean-dojo/LeanCopilot/issues/75) · [3](https://github.com/lean-dojo/LeanCopilot/issues/137) · [4](https://github.com/lean-dojo/LeanCopilot/issues/3)

### Re:Form (Dafny SFT and RL models)

**neural-model** · by Veri-Code · 0.5B / 1.5B / 3B / 7B / 14B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT · released 2025-07 · maintained

- **What it does:** Qwen2.5-family models trained on 18k Python-to-Dafny examples with supervised tuning and reinforcement learning rewarded by the real Dafny verifier, to generate verifiable Dafny code and specifications. Released from 0.5B up to a 14B RL model; the repo bundles a Dafny binary for a smoke test.
- **Good at:** Producing syntactically valid, verifiable Dafny even at tiny sizes; the only open size ladder for this job.
- **Weak at:** Trained on a narrow synthetic set (Python-to-Dafny), and the README lists no hardware needs or limitations.
- **What people say:** No outside threads found; the single GitHub issue is a Hugging Face staffer inviting the authors to upload the DafnyComp dataset.
- **Links:** [Hugging Face](https://huggingface.co/Veri-Code/ReForm-SFT-0.5B) · [Repo](https://github.com/Veri-Code/ReForm) · [Paper](https://huggingface.co/papers/2507.16331) · [Home](https://veri-code.github.io/ReForm-page/)
- **Discussion:** [1](https://github.com/Veri-Code/ReForm/issues/1)
- **Popularity:** 41 GitHub stars · 45 recent downloads · licence on record: mit

### Verus (verified Rust)

**library** · by Verus community (CMU / Microsoft and others) · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021 · active

- **What it does:** A SMT-based verifier for Rust code with specs and proofs written inline, aimed at low-level systems code.
- **Good at:** Verifying systems-level Rust with a familiar syntax.
- **Weak at:** Proof effort is high; open LLM support is research-grade only (AlphaVerus, and Microsoft AutoVerus/VeruSAGE which documents an OpenAI or Azure API key).
- **What people say:** The only related discussion is a GitHub pull request that ports Dafny's standard library lemmas about sequences, sets, maps and multisets into Verus, so users do not have to re-prove basic facts about those types.
- **Links:** [Repo](https://github.com/verus-lang/verus)
- **Discussion:** [1](https://github.com/verus-lang/verus/pull/622)
- **Popularity:** 4,015 GitHub stars · licence on record: MIT

### AlphaVerus

**library** · by CMU L3 · n/a (uses a served LLM) params · memory need unknown · runs on nvidia, cpu · licence: not stated in the repo · released 2024-12 · stale

- **What it does:** A self-improving loop for Verus (verified Rust): translate programs from a higher-resource language, search over fixes with verifier feedback (treefinement), and filter out reward-hacked specs. The README says to host the model locally with SGLang and set the Verus path.
- **Good at:** The clearest open recipe for bootstrapping Verus data without human proofs.
- **Weak at:** Needs a Verus build and a hosted model; a file the code requires is missing from the repo.
- **What people say:** A GitHub issue from someone trying to reproduce notes a required prompt file (final_system_prompt.rs) is not in the repository.
- **Links:** [Repo](https://github.com/cmu-l3/alphaverus) · [Paper](https://arxiv.org/abs/2412.06176) · [Home](https://alphaverus.github.io/)
- **Discussion:** [1](https://github.com/cmu-l3/alphaverus/issues/3)
- **Popularity:** 37 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “AlphaVerus is a novel framework that bootstraps formally verified code generation by iteratively translating programs from a higher-resource language and leveraging feedback from a verifier.” [source](https://github.com/cmu-l3/alphaverus)

### dafny-annotator

**library** · by metareflection · n/a (trains 7-8B models) params · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-11 · stale

- **What it does:** A tool that has a model add assertions, invariants and decreases clauses to Dafny methods until they verify, plus DafnySynth, a way to generate training programs; experiments used Llama 3.1 8B and CodeLlama 7B and DafnyBench.
- **Good at:** Closing the gap between a correct-but-unannotated Dafny method and a verified one.
- **Weak at:** Needs training and a Hugging Face gated model; data generation scripts touch a hosted model.
- **What people say:** One issue shows a user hit a crash demanding an OpenAI API key even though the README describes Llama; the author explained that line was older code unused in the paper experiments.
- **Links:** [Repo](https://github.com/metareflection/dafny-annotator) · [Paper](https://arxiv.org/abs/2411.15143)
- **Discussion:** [1](https://github.com/metareflection/dafny-annotator/issues/1)
- **Popularity:** 22 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “An annotation system that uses LLMs to add logical annotations (assertions, invariants, and decreases clauses) to Dafny methods.” “The *Annotator* is the component that uses an LLM and a simple search algorithm to annotate Dafny programs.” [source](https://github.com/metareflection/dafny-annotator)
- **Discussions that name it:** [1](https://github.com/metareflection/dafny-annotator/pull/3)

### LeanDojo ReProver (ByT5-small tactic generator)

**neural-model** · by LeanDojo team · 300M params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-06 · superseded

- **What it does:** A 300M byte-level model that proposes the next Lean tactic from the current goal; a retriever companion finds relevant premises.
- **Good at:** Tiny, CPU-friendly proof step suggestions.
- **Weak at:** Surpassed by the 7B-8B prover models; trained on mathlib, not code.
- **Research note (no link, unverified):** Still downloaded as the default for Lean Copilot; no live discussions.
- **Links:** [Hugging Face](https://huggingface.co/kaiyuy/leandojo-lean4-tacgen-byt5-small)
- **Popularity:** 15 Hugging Face likes · 353 recent downloads · licence on record: mit

## Where to watch

- github.com/dafny-lang/dafny, github.com/verus-lang/verus, github.com/leanprover/lean4
- github.com/sun-wendy/DafnyBench (benchmark and dataset)
- github.com/microsoft/verus-proof-synthesis (AutoVerus and VeruSAGE)
- Verina benchmark paper (arxiv.org/abs/2505.23135)
- huggingface.co/Veri-Code, huggingface.co/project-numina, huggingface.co/Goedel-LM
- Lean Zulip and the Dafny GitHub discussions
