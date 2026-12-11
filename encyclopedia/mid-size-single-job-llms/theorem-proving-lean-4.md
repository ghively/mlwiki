# Theorem proving (Lean 4)

*Family: [Mid-size single-job LLMs](README.md) · 23 entries · maturity: moving-fast · researched 2026-12-02*

Writes or suggests formal proofs in Lean 4 that the Lean compiler can check, either whole proofs from a statement or one tactic at a time.

**Uses:** Formal verification of maths and code; Autoformalizing problem statements; Proof search and proof golfing inside Lean editors

## State of play

Open 7-8B provers matured quickly: DeepSeek-Prover-V2-7B, Kimina distills (8B down to 0.6B), Goedel-Prover-V2-8B, BFS-Prover-V2-7B and StepFun-Prover, then in 2026 OProver-8B (retrieval plus compiler-feedback rounds), Pythagoras-4B and Goedel-Code-Prover-8B (verifying code). Mistral's Leanstral (119B-A6B, Apache-2.0, March and July 2026) is open but far too large for 16 GB. Almost all models target competition-style statements (MiniF2F-like), likely with test contamination, and pin older Lean or Mathlib versions. Practitioners on the Lean Zulip say Lean-specific models are of limited practical use today and prefer general coding models plus a compile-and-retry loop; tools like LLMLean and Lean Copilot wrap that. Classical automation (simp, omega, Aesop) remains the first thing to try.

## What's still missing

No small open prover reliable on current Mathlib and Lean versions or on research-level (non-competition) mathematics; no open small model that writes proofs in natural language and formalizes them end to end; training sets for the best models are mostly unreleased.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Aletheia-Prover-0.5B](#aletheia-prover-05b) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [BFS-Prover-V2 7B](#bfs-prover-v2-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [BFS-Prover-V2-32B (Q4_K_M)](#bfs-prover-v2-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [DaVinci-Prover-8B-midtrain](#davinci-prover-8b-midtrain) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [DeepSeek-Prover-V2 7B](#deepseek-prover-v2-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | DeepSeek model licence (card metadata blank; see repo) | maintained |
| [Goedel-Code-Prover 8B](#goedel-code-prover-8b) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Goedel-Prover-V2 8B](#goedel-prover-v2-8b) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Goedel-Prover-V2-32B (Q4_K_M)](#goedel-prover-v2-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | active |
| [Kimina-Autoformalizer 7B](#kimina-autoformalizer-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Kimina-Prover 1.7B and 0.6B (Distill and RL)](#kimina-prover-17b-and-06b-distill-and-rl) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | maintained |
| [Kimina-Prover-Distill 8B](#kimina-prover-distill-8b) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Lean 4 built-in automation (simp, omega, decide) and Aesop](#lean-4-built-in-automation-simp-omega-decide-and-aesop) | classical-method | ? | ? | cpu | Apache-2.0 | active |
| [Lean 4 verifiers and servers (kimina-lean-server, lean-lsp-mcp)](#lean-4-verifiers-and-servers-kimina-lean-server-lean-lsp-mcp) | tool-app | ? | ? | cpu | MIT (both) | maintained |
| [Lean Copilot](#lean-copilot) | tool-app | ? | ? | cpu, nvidia, apple | MIT | active |
| [LLMLean](#llmlean) | tool-app | ? | ? | cpu, nvidia, apple | MIT | active |
| [LLMLean-Optimize-9B](#llmlean-optimize-9b) | neural-model | 7 GB | ≤16 GB | cpu, nvidia, amd, apple | not stated on adapter card (base Qwen3.5-9B: Apache-2.0) | active |
| [OProver 8B](#oprover-8b) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Pythagoras-Prover 4B](#pythagoras-prover-4b) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [DeepSeek-Prover-V1.5-RL (7B)](#deepseek-prover-v15-rl-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | DeepSeek model licence | superseded |
| [Leanabell-Prover-V2 7B](#leanabell-prover-v2-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |
| [LeanDojo ReProver (ByT5 tactic generator)](#leandojo-reprover-byt5-tactic-generator) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | MIT | stale |
| [StepFun-Prover-Preview 7B](#stepfun-prover-preview-7b) | neural-model | 5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |
| [StepFun-Prover-Preview-32B (Q4_K_M)](#stepfun-prover-preview-32b-q4_k_m) | neural-model | 21.5 GB | 32 GB class | nvidia, apple, amd, cpu | Apache-2.0 | stale |

## Entries

### Aletheia-Prover-0.5B

**neural-model** · by Moissanite Labs (Foundation-0) · 0.5B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Qwen2.5-0.5B micro-specialist for two jobs: detecting Lean 4 soundness and trust-boundary bypasses (sorry, axiom, native_decide, unsafe and others) in strict JSON, and proposing tactics verified against a live Lean checker.
- **Good at:** Tiny auditor to guard against fake proofs in AI-generated Lean code.
- **Weak at:** Narrow scope on pure Init tactics; not a general prover.
- **Research note (no link, unverified):** Few downloads.
- **Links:** [Hugging Face](https://huggingface.co/ahrazzle/aletheia-prover-0.5b)
- **Family** (as declared on Hugging Face): adapter on [Qwen/Qwen2.5-0.5B](https://huggingface.co/Qwen/Qwen2.5-0.5B)
- **Popularity:** 487 recent downloads · licence on record: apache-2.0

### BFS-Prover-V2 7B

**neural-model** · by ByteDance Seed · 7.6B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-10 · maintained

- **What it does:** Tactic-by-tactic prover for Lean 4 meant to be used with best-first tree search, in 7B (and a 32B sibling).
- **Good at:** Step-level proving fits interactive and search-based workflows better than whole-proof models.
- **Weak at:** Needs a search harness; V1-7B is the earlier version.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/BFS-Prover-V2-7B) · [Repo](https://github.com/ByteDance-Seed/BFS-Prover-V2)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Math-7B](https://huggingface.co/Qwen/Qwen2.5-Math-7B)
- **Popularity:** 55 GitHub stars · 7 Hugging Face likes · 2,819 recent downloads · licence on record: apache-2.0

### BFS-Prover-V2-32B (Q4_K_M)

**neural-model** · by ByteDance Seed · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Step-level tactic generator for best-first proof search in Lean 4; Q4_K_M GGUF is 19.9 GB.
- **Good at:** Tactic prediction inside tree search.
- **Weak at:** Requires the search harness; no chat use.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/ByteDance-Seed/BFS-Prover-V2-32B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-32B](https://huggingface.co/Qwen/Qwen2.5-32B)
- **Popularity:** 12 Hugging Face likes · 247 recent downloads · licence on record: apache-2.0

### DaVinci-Prover-8B-midtrain

**neural-model** · by davinci-prover · 8.2B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Continued-pretraining checkpoint of Qwen3-8B-Base on a 33B-token Lean-focused mix with 32K sequences; a fine-tuned 9B SFT checkpoint is also listed.
- **Good at:** A base to build your own prover on.
- **Weak at:** Intermediate checkpoint, not a ready prover; sparse card.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/davinci-prover/davinci-prover-8B-midtrain)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-8B-Base](https://huggingface.co/Qwen/Qwen3-8B-Base)
- **Popularity:** 50 recent downloads · licence on record: apache-2.0

### DeepSeek-Prover-V2 7B

**neural-model** · by DeepSeek · 6.9B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: DeepSeek model licence (card metadata blank; see repo) · released 2025-04 · maintained

- **What it does:** 7B model built on DeepSeek-Prover-V1.5-Base, trained with recursive subgoal decomposition data from the 671B model, writing whole Lean 4 proofs.
- **Good at:** Widely mirrored with GGUF and MLX builds; the default small prover for many people.
- **Weak at:** Chat template had a tool-calling crash bug; mostly competition-style problems.
- **What people say:** HF threads: users ask whether the 7B is a distillation of the 671B, and a PR fixes a chat-template crash that would break tool-calling users.
- **Links:** [Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B) · [Repo](https://github.com/deepseek-ai/DeepSeek-Prover-V2)
- **Discussion:** [1](https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B/discussions/3) · [2](https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B/discussions/6)
- **Popularity:** 1,333 GitHub stars · 150 Hugging Face likes · 8,477 recent downloads
- **How it works, from the project's page** (picked by a model, not rewritten): “We introduce DeepSeek-Prover-V2, an open-source large language model designed for formal theorem proving in Lean 4, with initialization data collected through a recursive theorem proving pipeline powered by DeepSeek-V3.” [source](https://huggingface.co/deepseek-ai/DeepSeek-Prover-V2-7B)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43852517) · [2](https://github.com/deepseek-ai/DeepSeek-Prover-V2/issues/10) · [3](https://github.com/deepseek-ai/DeepSeek-Prover-V2/issues/5)

### Goedel-Code-Prover 8B

**neural-model** · by Goedel-LM · 8.2B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Qwen3-8B model for verifying code in Lean 4: it splits a verification goal into lemmas, proves each in an edit-compile-fix loop with the Lean compiler, and assembles them. Trained with reinforcement learning against online Lean verification.
- **Good at:** A rare open small model for proving code correct, not just maths.
- **Weak at:** Needs the surrounding hierarchical search harness; evaluated on only a few benchmarks.
- **Research note (no link, unverified):** Low downloads so far.
- **Links:** [Hugging Face](https://huggingface.co/Goedel-LM/Goedel-Code-Prover-8B) · [Repo](https://github.com/goedelcodeprover/Goedel-Code-Prover) · [Paper](https://arxiv.org/abs/2603.19329)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-8B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-8b)
- **Popularity:** 138 GitHub stars · 12 Hugging Face likes · 100 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Goedel-Code-Prover-8B is a Lean 4 proof generation model specialized in proof decomposition for code correctness verification.” [source](https://huggingface.co/Goedel-LM/Goedel-Code-Prover-8B)

### Goedel-Prover-V2 8B

**neural-model** · by Goedel-LM (Princeton and collaborators) · 8.2B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** Qwen3-8B-Base trained with expert iteration and compiler-feedback self-correction to write whole Lean 4 proofs from a formal statement. A 32B sibling exists but is out of scope.
- **Good at:** Strong competition-style formal proofs; Q4 GGUF is about 5 GB.
- **Weak at:** Pinned to an older Lean/Mathlib setup (Lean 4.9 in the repo); weak on theorems outside competition style; training data overlap with MiniF2F is likely.
- **What people say:** On the Lean Zulip a user ran it locally: it proved a sequence-constancy theorem, but failed on set-extensionality and a list isSuffixOf theorem. HF threads are only card edits.
- **Links:** [Hugging Face](https://huggingface.co/Goedel-LM/Goedel-Prover-V2-8B) · [Repo](https://github.com/Goedel-LM/Goedel-Prover-V2)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-8B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-8b)
- **Discussion:** [1](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/great.208b.20models.20for.20generating.20lean.20proofs.3F.html)
- **Popularity:** 202 GitHub stars · 29 Hugging Face likes · 7,922 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://github.com/Goedel-LM/Goedel-Prover-V2/issues/8) · [2](https://github.com/Goedel-LM/Goedel-Prover-V2/issues/4)

### Goedel-Prover-V2-32B (Q4_K_M)

**neural-model** · by Princeton Goedel-LM · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Lean 4 whole-proof generator with self-correction; Q4_K_M GGUF is 19.8 GB.
- **Good at:** Formal proofs of competition-style statements.
- **Weak at:** Needs a Lean checker loop; not a general chat model.
- **What people say:** One commenter says this model, which is built on Qwen3-32B, works extremely well for Lean proofs. The same commenter tried further fine-tuning it on Agda with a small, rough dataset and found it fairly successful.
- **Links:** [Hugging Face](https://huggingface.co/Goedel-LM/Goedel-Prover-V2-32B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-32B](../general-purpose-local-llms/general-purpose-32-gb-class-llms-20-36b-quantized-to-fit-24-28-gb.md#qwen3-32b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44675803)
- **Popularity:** 78 Hugging Face likes · 1,605 recent downloads · licence on record: apache-2.0

### Kimina-Autoformalizer 7B

**neural-model** · by Project Numina · 7.6B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-04 · maintained

- **What it does:** Turns natural-language problem statements into Lean 4 theorem statements, the step before proving.
- **Good at:** Open autoformalizer to produce training or evaluation problems.
- **Weak at:** Statements may compile yet differ in meaning from the original; human review needed.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/project-numina/Kimina-Autoformalizer-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder-7B-Instruct](../documents-text/table-question-answering-legacy.md#qwen25-coder-7b-instruct)
- **Popularity:** 21 Hugging Face likes · 219 recent downloads · licence on record: apache-2.0

### Kimina-Prover 1.7B and 0.6B (Distill and RL)

**neural-model** · by Project Numina and Kimi (Moonshot) · 1.7B / 0.6B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** The smallest open Lean 4 whole-proof models, available as distilled and RL-tuned checkpoints on Qwen3 bases.
- **Good at:** Run on a CPU or phone; a cheap way to sample many proof attempts.
- **Weak at:** Much weaker on hard theorems than the 7-8B models.
- **What people say:** Same thread asking for the distillation dataset; otherwise quiet.
- **Links:** [Hugging Face](https://huggingface.co/project-numina/Kimina-Prover-Distill-1.7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-1.7B](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#qwen3-17b)
- **Discussion:** [1](https://huggingface.co/project-numina/Kimina-Prover-Distill-1.7B/discussions/1)
- **Popularity:** 7 Hugging Face likes · 3,000 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “AI-MO/Kimina-Prover-Distill-1.7B is a theorem proving model developed by Project Numina and Kimi teams, focusing on competition style problem solving capabilities in Lean 4.” [source](https://huggingface.co/project-numina/Kimina-Prover-Distill-1.7B)

### Kimina-Prover-Distill 8B

**neural-model** · by Project Numina and Kimi (Moonshot) · 8.2B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** Qwen3-8B distilled from the large Kimina-Prover into a thinking-style whole-proof model.
- **Good at:** Good proofs at 8B with a reasoning trace.
- **Weak at:** Distillation dataset not released; competition-math focused.
- **What people say:** An HF thread asks whether the distillation dataset will be released; no answer found.
- **Links:** [Hugging Face](https://huggingface.co/project-numina/Kimina-Prover-Distill-8B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-8B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-8b)
- **Discussion:** [1](https://huggingface.co/project-numina/Kimina-Prover-Distill-1.7B/discussions/1)
- **Popularity:** 8 Hugging Face likes · 1,459 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “AI-MO/Kimina-Prover-Distill-8B is a theorem proving model developed by Project Numina and Kimi teams, focusing on competition style problem solving capabilities in Lean 4.” [source](https://huggingface.co/project-numina/Kimina-Prover-Distill-8B)
- **When to use it, from the project's page** (picked by a model, not rewritten): “AI-MO/Kimina-Prover-Distill-8B is a theorem proving model developed by Project Numina and Kimi teams, focusing on competition style problem solving capabilities in Lean 4.” [source](https://huggingface.co/project-numina/Kimina-Prover-Distill-8B)

### Lean 4 built-in automation (simp, omega, decide) and Aesop

**classical-method** · by Lean FRO and community · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2018 · active

- **What it does:** Non-neural proof automation: simplifier, linear-arithmetic and decision procedures, plus the Aesop white-box proof search, all shipped with Lean 4 and Mathlib.
- **Good at:** Solves a large share of routine goals instantly, with checked proofs and no GPU.
- **Weak at:** Fails on creative steps that learned provers guess.
- **What people say:** Lean experts on Zulip point out that general automation plus an LLM feedback loop is what users actually rely on.
- **Links:** [Repo](https://github.com/leanprover/lean4)
- **Discussion:** [1](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/Best.20open-source.2Fopen-access.20models.20for.20proving.20Lean.20thms.3F.html)
- **Popularity:** 10,612 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/leanprover/lean4/pull/4904) · [2](https://github.com/leanprover/lean4/pull/7671) · [3](https://github.com/leanprover/lean4/pull/6211) · [4](https://github.com/leanprover/lean4/pull/11257)

### Lean 4 verifiers and servers (kimina-lean-server, lean-lsp-mcp)

**tool-app** · by community · memory need unknown · runs on cpu · licence: MIT (both) · released 2025 · maintained

- **What it does:** Infrastructure that lets a model check proofs: a batch Lean server with client SDK, and an MCP server exposing the Lean language server's goals, errors and types to agents.
- **Good at:** The checking side that makes small provers usable in loops.
- **Weak at:** Version drift with Lean and Mathlib.
- **Links:** [Repo](https://github.com/project-numina/kimina-lean-server)
- **Popularity:** 220 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/project-numina/kimina-lean-server/issues/55) · [2](https://github.com/project-numina/kimina-lean-server/issues/58) · [3](https://github.com/project-numina/kimina-lean-server/issues/25)

### Lean Copilot

**tool-app** · by LeanDojo team · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2023-09 · active

- **What it does:** Lean 4 package that runs LLMs inside Lean to suggest tactics and premises and search for proofs, with built-in small models downloaded from Hugging Face.
- **Good at:** Native in the Lean editor flow; works locally.
- **Weak at:** Default models are old; setup needs Lake and downloads.
- **What people say:** Zulip participants cited Lean Copilot and LLMLean as the integrations to try rather than standalone models.
- **Links:** [Repo](https://github.com/lean-dojo/LeanCopilot)
- **Discussion:** [1](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/Best.20open-source.2Fopen-access.20models.20for.20proving.20Lean.20thms.3F.html)
- **Popularity:** 1,354 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Lean Copilot allows large language models (LLMs) to be used natively in Lean for proof automation, e.g., suggesting tactics/premises and searching for proofs.” “The tactic search_proof combines LLM-generated tactics with aesop to search for multi-tactic proofs.” [source](https://github.com/lean-dojo/LeanCopilot)
- **Discussions that name it:** [1](https://github.com/lean-dojo/LeanCopilot/issues/117) · [2](https://github.com/lean-dojo/LeanCopilot/issues/75) · [3](https://github.com/lean-dojo/LeanCopilot/issues/3)

### LLMLean

**tool-app** · by CMU L3 Lab · memory need unknown · runs on cpu, nvidia, apple · licence: MIT · released 2024-03 · active

- **What it does:** Lean 4 tools (llmstep, llmqed, llmoptimize) that call an LLM on your laptop or in the cloud and check suggestions with Lean.
- **Good at:** Local-first design with an LM Studio route for local models.
- **Weak at:** Requires a current Lean version (4.35 at last read).
- **What people say:** Named on Zulip as the integration worth using.
- **Links:** [Repo](https://github.com/cmu-l3/llmlean)
- **Discussion:** [1](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/Best.20open-source.2Fopen-access.20models.20for.20proving.20Lean.20thms.3F.html)
- **Popularity:** 225 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “LLMLean integrates LLMs and Lean for tactic suggestions, proof completion, proof optimization, and more.” [source](https://github.com/cmu-l3/llmlean)
- **Discussions that name it:** [1](https://github.com/cmu-l3/llmlean/pull/11)

### LLMLean-Optimize-9B

**neural-model** · by CMU L3 Lab · 9B (LoRA adapter) params · needs about 7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: not stated on adapter card (base Qwen3.5-9B: Apache-2.0) · released 2026-11 · active

- **What it does:** Qwen3.5-9B LoRA that rewrites existing Lean 4 proofs to be shorter or cleaner, trained on verified rewrites from Mathlib, Batteries and other projects; available through LM Studio for LLMLean.
- **Good at:** Practical task (proof golfing) with Lean-verified training data; runs locally.
- **Weak at:** Training data was distilled from a closed teacher model; very new.
- **Research note (no link, unverified):** A few hundred downloads for the GGUF.
- **Links:** [Hugging Face](https://huggingface.co/l3lab/llmlean-optimize-9B-v0.1)
- **Family** (as declared on Hugging Face): adapter on [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Popularity:** 1 Hugging Face likes · 43 recent downloads

### OProver 8B

**neural-model** · by m-a-p (Multimodal Art Projection) · 8.2B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** Agentic whole-proof prover: it retrieves compiler-verified proofs from memory, writes an attempt, runs the Lean compiler and revises on failure over several rounds; the same loop is used in training. 32B sibling also exists.
- **Good at:** Reported by its authors to beat much larger earlier provers; retrieval plus compiler feedback is built into the model.
- **Weak at:** Needs the surrounding loop and a memory of proofs; authors' own evaluation only.
- **Research note (no link, unverified):** Early days (hundreds of downloads).
- **Links:** [Hugging Face](https://huggingface.co/m-a-p/OProver-8B) · [Paper](https://arxiv.org/abs/2605.17283)
- **Popularity:** 2 Hugging Face likes · 526 recent downloads · licence on record: apache-2.0

### Pythagoras-Prover 4B

**neural-model** · by Pythagoras-LM · 4.4B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** Qwen3-4B-based family of compute-efficient Lean provers; a diffusion variant and a 32B sibling exist.
- **Good at:** Authors claim it beats far larger earlier provers while fitting 4-6 GB GPUs; GGUF available.
- **Weak at:** Claims are the authors' own; paper link on the card is still a placeholder.
- **Research note (no link, unverified):** A Lean-focused web search surfaces it as a notable small prover.
- **Links:** [Hugging Face](https://huggingface.co/Pythagoras-LM/Pythagoras-Prover-4B) · [Repo](https://github.com/Pythagoras-LM/Pythagoras-Prover)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3-4B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#qwen3-4b)
- **Popularity:** 9 GitHub stars · 9 Hugging Face likes · 2,382 recent downloads · licence on record: apache-2.0

### DeepSeek-Prover-V1.5-RL (7B)

**neural-model** · by DeepSeek · 6.9B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: DeepSeek model licence · released 2024-08 · superseded

- **What it does:** Earlier 7B prover with proof-assistant feedback RL and a tree-search variant.
- **Good at:** Historic baseline; many tutorials use it.
- **Weak at:** Outclassed by V2 and later models.
- **What people say:** Discussion threads ask whether a vLLM demo exists; one reply notes the released prover runs a multi-step search rather than one-shot generation, so vLLM alone would not reproduce it. A config fix to the llama model type was accepted. One user asks for a 236B version.
- **Links:** [Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-Prover-V1.5-RL)
- **Family** (as declared on Hugging Face): fine-tuned from [deepseek-ai/DeepSeek-Prover-V1.5-SFT](https://huggingface.co/deepseek-ai/DeepSeek-Prover-V1.5-SFT)
- **Discussion:** [1](https://huggingface.co/deepseek-ai/DeepSeek-Prover-V1.5-RL/discussions/4) · [2](https://huggingface.co/deepseek-ai/DeepSeek-Prover-V1.5-RL/discussions/2) · [3](https://huggingface.co/deepseek-ai/DeepSeek-Prover-V1.5-RL/discussions/9)
- **Popularity:** 66 Hugging Face likes · 2,120 recent downloads · licence on record: other

### Leanabell-Prover-V2 7B

**neural-model** · by stoney0062 · 7.6B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-08 · stale

- **What it does:** Prover continued from Kimina or DeepSeek bases using post-training with verifier feedback; community GGUFs exist.
- **Good at:** Open training approach based on verifier feedback.
- **Weak at:** Few downloads and no maintenance signal.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/stoney0062/Leanabell-Prover-V2-KM)
- **Popularity:** 1 Hugging Face likes · 19 recent downloads · licence on record: apache-2.0

### LeanDojo ReProver (ByT5 tactic generator)

**neural-model** · by LeanDojo team (Caltech, NVIDIA and others) · 0.3B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-06 · stale

- **What it does:** Small ByT5 model that suggests the next Lean tactic and a retriever for premises; built into Lean Copilot as its default local model.
- **Good at:** Runs on CPU in seconds, so it works for interactive step suggestions.
- **Weak at:** Far weaker than 2025-26 models; trained on older Mathlib.
- **What people say:** On Zulip an expert said Lean-specific next-step models are hard to use in practice and recommended general coding models with a feedback loop.
- **Links:** [Hugging Face](https://huggingface.co/kaiyuy/leandojo-lean4-tacgen-byt5-small) · [Repo](https://github.com/lean-dojo/LeanDojo)
- **Discussion:** [1](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/Best.20open-source.2Fopen-access.20models.20for.20proving.20Lean.20thms.3F.html)
- **Popularity:** 857 GitHub stars · 15 Hugging Face likes · 353 recent downloads · licence on record: mit

### StepFun-Prover-Preview 7B

**neural-model** · by StepFun · 7.6B params · needs about 5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-08 · stale

- **What it does:** Prover trained with tool-integrated reasoning: it interacts with a Lean environment during generation.
- **Good at:** Early example of interleaving proof attempts with compiler feedback.
- **Weak at:** Preview release; superseded by later agentic provers.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/stepfun-ai/StepFun-Prover-Preview-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [DeepSeek-R1-Distill-Qwen-7B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#deepseek-r1-distill-qwen-7b)
- **Popularity:** 3 Hugging Face likes · 2,140 recent downloads · licence on record: apache-2.0

### StepFun-Prover-Preview-32B (Q4_K_M)

**neural-model** · by StepFun · 32B params · needs about 21.5 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Apache-2.0 · released 2025-08 · stale

- **What it does:** Tool-integrated Lean 4 prover that iterates with Lean feedback; Q4_K_M GGUF is 19.9 GB.
- **Good at:** Interactive proof refinement with a Lean verifier.
- **Weak at:** Preview release; needs the Lean tool loop.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/stepfun-ai/StepFun-Prover-Preview-32B)
- **Family** (as declared on Hugging Face): fine-tuned from [DeepSeek-R1-Distill-Qwen-32B (Q4_K_M)](../mid-size-single-job-llms/small-math-reasoners.md#deepseek-r1-distill-qwen-32b-q4_k_m)
- **Popularity:** 11 Hugging Face likes · 2,139 recent downloads · licence on record: apache-2.0

## Where to watch

- Lean Zulip Machine Learning for Theorem Proving stream
- project-numina, Goedel-LM, ByteDance-Seed, m-a-p and deepseek-ai on Hugging Face
- lean-dojo, cmu-l3 and leanprover-community repos
- arXiv cs.AI/cs.LO 'Lean 4 prover'
