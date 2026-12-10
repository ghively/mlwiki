# Tiny recursive puzzle solvers

*Family: [Mid-size single-job LLMs](README.md) · 12 entries · maturity: research-only · researched 2026-12-02*

Very small neural networks, often under 30M parameters, that solve logic puzzles like Sudoku, mazes and ARC grids by repeatedly refining an answer in a loop.

**Uses:** Puzzle and reasoning research; ARC Prize experiments; Learning how iterative reasoning works on a single GPU

## State of play

HRM (27M, mid 2025) and TRM (7M, Oct 2025) showed that tiny networks trained from scratch on a single task family can beat large language models on Sudoku, mazes and ARC, which made the idea very popular. ARC Prize ran its own HRM analysis, and a December 2025 paper on the TRM checkpoint (arXiv 2512.11847) concludes the ARC result comes from task-specific conditioning and heavy test-time compute rather than deep internal reasoning; GitHub issues also question parameter counting and train/test overlap. In 2026 independent projects pushed further, such as the looped mdlARC transformers and the NVARC competition recipe, and an April 2026 paper (arXiv 2604.18839) proposes a diffusion-style variant. Exact solvers (Z3, CP-SAT, SAT) remain far faster and perfect for Sudoku. Everything here is research-grade; no product or standard library exists.

## What's still missing

No tiny recursive model that generalises across puzzle families without per-task training; no maintained general-purpose library or inference package; ARC-AGI-3 (interactive) solvers found rely on frontier multimodal models and so are excluded.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [CGAR (curriculum-guided adaptive recursion)](#cgar-curriculum-guided-adaptive-recursion) | neural-model | 1 GB | ≤16 GB | nvidia | MIT | active |
| [looped mdlARC](#looped-mdlarc) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple | MIT-0 | active |
| [MLX ports of TRM and HRM](#mlx-ports-of-trm-and-hrm) | library | 1 GB | ≤16 GB | apple | MIT / not stated | maintained |
| [nano-trm and other TRM re-implementations](#nano-trm-and-other-trm-re-implementations) | library | 1 GB | ≤16 GB | nvidia, cpu, apple | MIT / Apache-2.0 | maintained |
| [NVARC (ARC Prize 2025 solution)](#nvarc-arc-prize-2025-solution) | neural-model | 12 GB | ≤16 GB | nvidia | no licence stated | maintained |
| [Published TRM / HRM checkpoints](#published-trm--hrm-checkpoints) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple | mixed (see each repo) | maintained |
| [PySAT and CaDiCaL](#pysat-and-cadical) | classical-method | ? | ? | cpu | MIT (both) | active |
| [tiny-recursive-model (lucidrains)](#tiny-recursive-model-lucidrains) | library | 1 GB | ≤16 GB | nvidia, cpu, apple | MIT | maintained |
| [TRM (Tiny Recursive Model)](#trm-tiny-recursive-model) | neural-model | 2 GB | ≤16 GB | nvidia, cpu, apple | MIT | maintained |
| [Z3 and OR-Tools CP-SAT](#z3-and-or-tools-cp-sat) | classical-method | ? | ? | cpu | MIT (Z3) / Apache-2.0 (OR-Tools) | active |
| [ARC-DSL and re-arc](#arc-dsl-and-re-arc) | classical-method | ? | ? | cpu | MIT | stale |
| [HRM (Hierarchical Reasoning Model)](#hrm-hierarchical-reasoning-model) | neural-model | 1 GB | ≤16 GB | nvidia, cpu, apple | Apache-2.0 | superseded |

## Entries

### CGAR (curriculum-guided adaptive recursion)

**neural-model** · by community (Kaleemullahqasim) · 7M-class params · needs about 1 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-08 · active

- **What it does:** Training method (curriculum-guided adaptive recursion) that the repo says makes training of tiny recursive models faster.
- **Good at:** Aims to cut the compute cost of reproducing TRM-style results.
- **Weak at:** Small community; one author.
- **What people say:** Users ask for a quick-start script to load the checkpoint and evaluate it, since the repo covers data generation and pretraining but not loading. One reporter says that following the git instructions from scratch leaves modules missing.
- **Links:** [Hugging Face](https://huggingface.co/Kaleemullah/trm-cgar-sudoku) · [Repo](https://github.com/Kaleemullahqasim/CGAR)
- **Discussion:** [1](https://huggingface.co/Kaleemullah/trm-cgar-sudoku/discussions/1)
- **Popularity:** 8 GitHub stars · 4 Hugging Face likes · 10 recent downloads · licence on record: MIT

### looped mdlARC

**neural-model** · by community (mvakde) · 1M-100M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT-0 · released 2025-12 · active

- **What it does:** Small transformers trained only on ARC puzzles with no pretrained language model; the 2026 version loops its weights. Earlier versions (28M, 75M) are tagged in the repo.
- **Good at:** Reports strong ARC results from tiny models trained for a few dollars, with a public data-efficiency study.
- **Weak at:** Trained per benchmark; claims are the author's own and measured on Kaggle's limited-compute setup.
- **What people say:** Users who tried to reproduce it found the repo's reported score close, but reported much weaker results on ARC v2. Others asked for the dataset generation code and a license file.
- **Links:** [Repo](https://github.com/mvakde/mdlARC) · [Home](https://mvakde.github.io/blog/looped-mdlarc/)
- **Discussion:** [1](https://github.com/mvakde/mdlARC/issues/14) · [2](https://github.com/mvakde/mdlARC/issues/4)
- **Popularity:** 315 GitHub stars · licence on record: MIT-0

### MLX ports of TRM and HRM

**library** · by community · 7M-27M params · needs about 1 GB of memory (estimate) · runs on apple · licence: MIT / not stated · released 2025-08 · maintained

- **What it does:** MLX implementations of TRM (mlx-trm) and HRM (hrm-mlx) for Apple silicon.
- **Good at:** Train and run tiny reasoners on a Mac without CUDA or the flash-attn build issues.
- **Weak at:** Smaller communities and less testing.
- **Research note (no link, unverified):** HRM's GPU install problems make Apple ports an attractive route.
- **Links:** [Repo](https://github.com/stockeh/mlx-trm)
- **Popularity:** 79 GitHub stars

### nano-trm and other TRM re-implementations

**library** · by community · 7M-class params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT / Apache-2.0 · released 2025-10 · maintained

- **What it does:** Further independent TRM re-implementations, for example nano-trm (olivkoch) and a reproduction repo (pramodith).
- **Good at:** Useful for learning and for verifying the paper's claims.
- **Weak at:** Quality varies.
- **What people say:** The official repo's 'from scratch implementation' issue (16 comments) shows steady demand for these.
- **Links:** [Repo](https://github.com/olivkoch/nano-trm)
- **Discussion:** [1](https://github.com/SamsungSAILMontreal/TinyRecursiveModels/issues/18)
- **Popularity:** 130 GitHub stars · licence on record: MIT

### NVARC (ARC Prize 2025 solution)

**neural-model** · by NVIDIA Kaggle Grandmasters (Sorokin, Puget) · 4B (plus TRM) params · needs about 12 GB of memory (estimate) · runs on nvidia · licence: no licence stated · released 2025-12 · maintained

- **What it does:** Competition solution combining a Qwen3-4B model with test-time training, an improved ARC Prize 2024-winner pipeline, an improved TRM and 103K synthetic puzzles. Released as code plus Kaggle datasets.
- **Good at:** Open recipe from a competition winner that fits 4 small GPUs; synthetic data pipeline is reusable.
- **Weak at:** Training and test-time adaptation need real GPUs; tuned to ARC-AGI-2.
- **Research note (no link, unverified):** The mdlARC README refers to it as the previous year's winner.
- **Links:** [Repo](https://github.com/1ytic/NVARC)
- **Popularity:** 154 GitHub stars

### Published TRM / HRM checkpoints

**neural-model** · by ARC Prize, Sapient, alphaXiv, community · 7M-27M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: mixed (see each repo) · released 2025-10 · maintained

- **What it does:** Pretrained weights on HF for Sudoku-Extreme, maze and ARC, including ARC Prize's verification checkpoint for TRM and Sapient's HRM checkpoints.
- **Good at:** Lets you try the models without weeks of training.
- **Weak at:** Checkpoints are task-specific.
- **Research note (no link, unverified):** The ARC Prize verification checkpoint is the one researchers used to analyse TRM (see the paper analyses of the ARC checkpoint).
- **Links:** [Hugging Face](https://huggingface.co/arcprize/trm_arc_prize_verification)
- **Popularity:** 26 Hugging Face likes · licence on record: mit

### PySAT and CaDiCaL

**classical-method** · by community / Armin Biere · memory need unknown · runs on cpu · licence: MIT (both) · released 2016 · active

- **What it does:** SAT solver toolkit (PySAT) and the state-of-the-art CaDiCaL solver for puzzle and logic problems encoded as Boolean clauses.
- **Good at:** Fast, proofable solving.
- **Weak at:** Encoding effort.
- **Links:** [Repo](https://github.com/pysathq/pysat)
- **Popularity:** 468 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/pysathq/pysat/issues/7) · [2](https://github.com/pysathq/pysat/issues/2) · [3](https://github.com/pysathq/pysat/issues/53)

### tiny-recursive-model (lucidrains)

**library** · by community (lucidrains) · 7M-class params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2025-10 · maintained

- **What it does:** Clean unofficial PyTorch implementation of TRM for those who find the official repo hard to use.
- **Good at:** Readable reference code.
- **Weak at:** Unofficial; check against the paper.
- **What people say:** Practitioners cite the Tiny Recursive Model as a sign that small recursive networks can improve performance on puzzle tasks. Users of this PyTorch port have asked about reimplementing a follow-up paper and about how to shape the y and z tensors in the forward pass.
- **Links:** [Repo](https://github.com/lucidrains/tiny-recursive-model)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45774235) · [2](https://news.ycombinator.com/item?id=48338183) · [3](https://github.com/lucidrains/tiny-recursive-model/issues/4) · [4](https://github.com/lucidrains/tiny-recursive-model/issues/2)
- **Popularity:** 193 GitHub stars · licence on record: MIT

### TRM (Tiny Recursive Model)

**neural-model** · by Samsung SAIL Montreal · 7M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2025-10 · maintained

- **What it does:** A tiny network (about 7M parameters for Sudoku and maze) that recursively refines its own answer and a latent state, instead of generating text. Trained per task from scratch.
- **Good at:** Solves hard Sudoku, mazes and many ARC puzzles with a model small enough to train and run on one GPU.
- **Weak at:** Each model is task-specific; the ARC version relies on per-puzzle embeddings and heavy test-time augmentation, so it does not generalise like an LLM. Repo is temporarily read-only.
- **What people say:** GitHub issues raise the question that the 7M figure excludes a very large puzzle-embedding table for ARC (about 435M if counted), ask how it handles unseen puzzles, and discuss an overlap of train and test puzzles that the author says comes from how ARC splits tasks. People praise the simplicity versus HRM.
- **Links:** [Repo](https://github.com/SamsungSAILMontreal/TinyRecursiveModels) · [Paper](https://arxiv.org/abs/2510.04871)
- **Discussion:** [1](https://github.com/SamsungSAILMontreal/TinyRecursiveModels/issues/18) · [2](https://github.com/SamsungSAILMontreal/TinyRecursiveModels/issues/15)
- **Popularity:** 6,540 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/SamsungSAILMontreal/TinyRecursiveModels/issues/9) · [2](https://github.com/SamsungSAILMontreal/TinyRecursiveModels/issues/26)

### Z3 and OR-Tools CP-SAT

**classical-method** · by Microsoft Research / Google · memory need unknown · runs on cpu · licence: MIT (Z3) / Apache-2.0 (OR-Tools) · released 2015 · active

- **What it does:** General constraint and SMT solvers that solve Sudoku and many logic puzzles exactly in milliseconds on a CPU.
- **Good at:** Exact and instant for Sudoku, scheduling and constraint puzzles, with no training.
- **Weak at:** You have to write the rules; useless on ARC-style perception puzzles with no formal rules.
- **Research note (no link, unverified):** Frequently cited as the sanity check for neural Sudoku claims.
- **Links:** [Repo](https://github.com/Z3Prover/z3)
- **Popularity:** 13,038 GitHub stars

### ARC-DSL and re-arc

**classical-method** · by community (Michael Hodel) · memory need unknown · runs on cpu · licence: MIT · released 2024-04 · stale

- **What it does:** A hand-written domain-specific language for ARC transformations and generators that create unlimited new ARC-like tasks; the basis for program-search and synthetic-data approaches.
- **Good at:** Symbolic route to ARC and a source of training data for neural models.
- **Weak at:** Search space explodes; requires writing or learning programs per task.
- **Research note (no link, unverified):** The NVARC and mdlARC projects use synthetic-puzzle data in the same spirit.
- **Links:** [Repo](https://github.com/michaelhodel/arc-dsl)
- **Popularity:** 349 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/michaelhodel/arc-dsl/issues/8) · [2](https://github.com/michaelhodel/arc-dsl/issues/2)

### HRM (Hierarchical Reasoning Model)

**neural-model** · by Sapient Intelligence · 27M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: Apache-2.0 · released 2025-07 · superseded

- **What it does:** 27M-parameter model with a fast low-level and slow high-level recurrent module, trained on Sudoku-Extreme, maze and ARC; checkpoints published.
- **Good at:** Sparked the tiny-reasoner trend; checkpoints for Sudoku and ARC-2 exist.
- **Weak at:** Hard to reproduce: FlashAttention version and adam-atan2 build problems; ARC Prize built an analysis repo to replicate it and probe what drives the ARC results.
- **What people say:** Issues are dominated by install failures (adam_atan2_backend missing) and reproduction on A100 vs H100, with one user fixing it by downgrading flash-attn. The ARC Prize team published an analysis repo that reproduced and dissected the results.
- **Links:** [Hugging Face](https://huggingface.co/sapientinc/HRM-checkpoint-sudoku-extreme) · [Repo](https://github.com/sapientinc/HRM) · [Paper](https://arxiv.org/abs/2506.21734)
- **Discussion:** [1](https://github.com/sapientinc/HRM/issues/82) · [2](https://github.com/arcprize/hierarchical-reasoning-model-analysis)
- **Popularity:** 12,674 GitHub stars · 20 Hugging Face likes · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Inspired by the hierarchical and multi-timescale processing in the human brain, we propose the Hierarchical Reasoning Model (HRM), a novel recurrent architecture that attains significant computational depth while maintaining both training stability and efficiency.” “HRM executes sequential reasoning tasks in a single forward pass without explicit supervision of the intermediate process, through two interdependent recurrent modules: a high-level module responsible for slow, abstract planning, and a low-level module handling rapid, detailed computations.” [source](https://github.com/sapientinc/HRM)

## Where to watch

- SamsungSAILMontreal/TinyRecursiveModels and sapientinc/HRM issues
- ARC Prize leaderboard and blog
- mvakde/mdlARC and 1ytic/NVARC
- arXiv search for 'tiny recursive' and 'looped transformer'
- r/MachineLearning
