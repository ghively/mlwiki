# Imperfect-information game solvers (CFR, postflop-solver, OpenSpiel CFR)

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 15 entries · maturity: moving-fast · researched 2026-12-02*

Compute near-optimal strategies for games with hidden information (poker, Liar's Dice, Dou Dizhu) using counterfactual regret minimisation and related equilibrium methods.

**Uses:** Poker study and strategy review (postflop solvers); Research on equilibrium finding and exploitability; Card-game bots and agents; Teaching game theory

## State of play

The open-source postflop poker solvers (WASM Postflop, Desktop Postflop and the Rust postflop-solver behind them, plus TexasSolver) are usable on a normal PC, but the main open Rust solver's author suspended development in October 2023 to start a commercial solver. Paid local Windows apps such as PioSOLVER and GTO+ remain what many serious players use. For research, OpenSpiel (CFR on Kuhn and Leduc poker, Goofspiel and more) and RLCard are the standard environments, and ReBeL's code covers only Liar's Dice. Neural agents like DouZero show learning-based play in Dou Dizhu on modest hardware. Superhuman-scale poker training (Pluribus-style) is still outside a 16 GB setup.

## What's still missing

No actively developed open preflop-plus-postflop solver after postflop-solver's suspension; no open superhuman multiplayer poker model that fits in 16 GB. No Reddit threads were read in this pass.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Discounted CFR / CFR+ (classical method)](#discounted-cfr--cfr-classical-method) | classical-method | 1 GB | ≤16 GB | cpu, nvidia | n/a (published methods) | maintained |
| [Gambit](#gambit) | library | 0.5 GB | ≤16 GB | cpu | GPL-2.0 | active |
| [GTO+](#gto) | tool-app | 2 GB | ≤16 GB | cpu | paid, closed-source local app (price not confirmed on the page read) | active |
| [noambrown/poker_solver](#noambrownpoker_solver) | library | 2 GB | ≤16 GB | cpu | MIT | maintained |
| [OpenSpiel](#openspiel) | library | 2 GB | ≤16 GB | cpu, apple | Apache-2.0 | active |
| [PioSOLVER](#piosolver) | tool-app | 4 GB | ≤16 GB | cpu | paid, closed-source local app (price not confirmed on the page read) | active |
| [PokerKit](#pokerkit) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [RLCard](#rlcard) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [robopoker](#robopoker) | library | ? | ? | cpu | MIT | active |
| [TexasSolver](#texassolver) | tool-app | 4 GB | ≤16 GB | cpu | AGPL-3.0 (commercial licence needed to embed the solver code or run it as a service) | maintained |
| [Desktop Postflop](#desktop-postflop) | tool-app | 2 GB | ≤16 GB | cpu | AGPL-3.0 | stale |
| [DouZero](#douzero) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [postflop-solver](#postflop-solver) | library | 2 GB | ≤16 GB | cpu | AGPL-3.0 | stale |
| [ReBeL (Liar's Dice)](#rebel-liars-dice) | neural-model | ? | ? | cpu, nvidia | Apache-2.0 | stale |
| [WASM Postflop](#wasm-postflop) | tool-app | 2 GB | ≤16 GB | browser, cpu | AGPL-3.0 | stale |

## Entries

### Discounted CFR / CFR+ (classical method)

**classical-method** · by community (academic) · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: n/a (published methods) · released 2007 · maintained

- **What it does:** Counterfactual regret minimisation repeatedly plays both sides of a game and averages the strategy, which converges toward a Nash equilibrium in two-player zero-sum games. CFR+ and Discounted CFR speed it up; implemented in OpenSpiel, postflop-solver and poker_solver.
- **Good at:** Reliable convergence in two-player zero-sum imperfect-information games.
- **Weak at:** Memory explodes with game size; multiplayer guarantees are weak.
- **Research note (no link, unverified):** ReBeL's README notes CFR-based training is pretty slow.

### Gambit

**library** · by Gambit project · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-2.0 · released unknown · active

- **What it does:** Package for non-cooperative game theory: build games in extensive or strategic form, compute Nash equilibria and quantal response equilibria. Python package pygambit on PyPI.
- **Good at:** Exact equilibria for small to medium game trees.
- **Weak at:** Does not scale to full poker.
- **What people say:** A pull request fixes the catalog update script, which imported whichever pygambit was installed on the path rather than a fresh build of the package.
- **Links:** [Repo](https://github.com/gambitproject/gambit)
- **Discussion:** [1](https://github.com/gambitproject/gambit/pull/974)
- **Popularity:** 608 GitHub stars · licence on record: GPL-2.0

### GTO+

**tool-app** · by GTO+ · needs about 2 GB of memory (estimate) · runs on cpu · licence: paid, closed-source local app (price not confirmed on the page read) · released unknown · active

- **What it does:** Self-contained Hold'em game-theory analysis software for postflop heads-up spots, with small save files.
- **Good at:** Lightweight standalone analysis.
- **Weak at:** Paid; heads-up focus.
- **What people say:** Poker study advice recommends it as one of the solvers to get for serious postflop work, alongside PioSOLVER and GTOWizard.
- **Links:** [Home](https://www.gtoplus.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41009139)

### noambrown/poker_solver

**library** · by Noam Brown · needs about 2 GB of memory (estimate) · runs on cpu · licence: MIT · released unknown · maintained

- **What it does:** A river-subgame solver for no-limit hold'em with CFR, CFR+, external-sampling MCCFR, fictitious play and DCFR, with a Python reference implementation and an optimised C++ solver, validated on Kuhn and Leduc poker.
- **Good at:** Clear reference code for comparing CFR variants.
- **Weak at:** River only; very new (2 commits when read).
- **Research note (no link, unverified):** About 170 stars; no forum thread read.
- **Links:** [Repo](https://github.com/noambrown/poker_solver)
- **Popularity:** 173 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository builds a no-limit Texas hold'em river subgame solver, starting with Kuhn and Leduc poker for validation.” [source](https://github.com/noambrown/poker_solver)

### OpenSpiel

**library** · by Google DeepMind · needs about 2 GB of memory (estimate) · runs on cpu, apple · licence: Apache-2.0 · released 2019 · active

- **What it does:** A collection of game environments and algorithms for reinforcement learning and search, covering perfect and imperfect information games, with C++ core and Python bindings. Tutorials implement CFR and REINFORCE on Kuhn poker, Leduc poker and Goofspiel.
- **Good at:** Reference CFR and many other algorithms across dozens of games; research reproducibility.
- **Weak at:** Not a tool for solving full poker; recent issues report memory-safety bugs in parsers and missing Windows wheels for some games.
- **What people say:** The open issues (46) include heap and stack overflow reports in parsers, universal poker rule bugs, and missing Hanabi and universal poker in Windows wheels.
- **Links:** [Repo](https://github.com/google-deepmind/open_spiel)
- **Discussion:** [1](https://github.com/google-deepmind/open_spiel/issues)
- **Popularity:** 5,635 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38710475) · [2](https://news.ycombinator.com/item?id=33823753) · [3](https://github.com/google-deepmind/open_spiel/pull/376)

### PioSOLVER

**tool-app** · by Piosolutions · needs about 4 GB of memory (estimate) · runs on cpu · licence: paid, closed-source local app (price not confirmed on the page read) · released unknown · active

- **What it does:** Commercial Hold'em GTO solver; version 3.12 added 6-Plus Hold'em and smaller save files. The download-and-run model is implied but not stated on the page read.
- **Good at:** Fast, widely used for professional study.
- **Weak at:** Paid; not open source.
- **What people say:** Players describe it as the first public poker solver and value its node-locking feature for building exploitative strategies against a modelled opponent. Study advice often lists it alongside GTO+ and GTOWizard as the solver to get for serious work.
- **Links:** [Home](https://piosolver.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41002139) · [2](https://news.ycombinator.com/item?id=39463163) · [3](https://news.ycombinator.com/item?id=41009139)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49115335)

### PokerKit

**library** · by University of Toronto CPRG (uoftcprg) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2023 · active

- **What it does:** Python library that simulates many poker variants and evaluates hands, used as the game-engine layer for bots and analysis.
- **Good at:** Correct rule handling across poker variants.
- **Weak at:** Not a solver.
- **What people say:** Poker bot builders use it as the game engine for simulations, and one project credits it for that role. A reported bug in heads-up no-limit simulations has the big blind acting before the small blind.
- **Links:** [Repo](https://github.com/uoftcprg/pokerkit)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45731532) · [2](https://github.com/uoftcprg/pokerkit/issues/24)
- **Popularity:** 532 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “PokerKit is an open-source software library, written in pure Python, for simulating games, evaluating hands, and facilitating statistical analysis, developed by the Universal, Open, Free, and Transparent Computer Poker Research Group.” “PokerKit supports an extensive array of poker variants and it provides a flexible architecture for users to define their custom games.” [source](https://github.com/uoftcprg/pokerkit)
- **When to use it, from the project's page** (picked by a model, not rewritten): “The library can be used in a variety of use cases, from poker AI development, and tool creation, to online poker casino implementation.” [source](https://github.com/uoftcprg/pokerkit)
- **Discussions that name it:** [1](https://github.com/uoftcprg/pokerkit/issues/26) · [2](https://github.com/uoftcprg/pokerkit/issues/38) · [3](https://github.com/uoftcprg/pokerkit/issues/28) · [4](https://github.com/uoftcprg/pokerkit/issues/31)

### RLCard

**library** · by DATA Lab (datamllab) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2019 · maintained

- **What it does:** Toolkit for reinforcement learning in card games (Dou Dizhu, Mahjong, Texas hold'em, Leduc and others) with ready-made agents such as DQN, NFSP, DeepCFR and DouZero-style DMC.
- **Good at:** Quickly trying RL agents on card games.
- **Weak at:** Docs are partly outdated; many open how-do-I issues.
- **What people say:** Open issues (about 70) include outdated hosted docs, how to save or access agents such as DeepCFR, training no-limit hold'em agents and Dou Dizhu convergence time on CPU.
- **Links:** [Repo](https://github.com/datamllab/rlcard)
- **Discussion:** [1](https://github.com/datamllab/rlcard/issues)
- **Popularity:** 3,590 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “RLCard is a toolkit for Reinforcement Learning (RL) in card games.” [source](https://github.com/datamllab/rlcard)
- **Discussions that name it:** [1](https://github.com/datamllab/rlcard/issues/240) · [2](https://github.com/datamllab/rlcard/pull/280)

### robopoker

**library** · by community (krukah) · memory need unknown · runs on cpu · licence: MIT · released unknown · active

- **What it does:** A poker AI written in Rust that aims for functional parity with Pluribus. Its README reports a measured losing result against Slumbot over 86K hands, so it is not superhuman.
- **Good at:** An open codebase for full-game poker AI research.
- **Weak at:** Not yet strong; training a full blueprint may need far more than 16 GB.
- **Research note (no link, unverified):** Author is open that the live result against Slumbot is a loss and some litmus checks fail.
- **Links:** [Repo](https://github.com/krukah/robopoker)
- **Popularity:** 236 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/krukah/robopoker/issues/35) · [2](https://github.com/krukah/robopoker/issues/41)

### TexasSolver

**tool-app** · by community (bupticybee) · needs about 4 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 (commercial licence needed to embed the solver code or run it as a service) · released unknown · maintained

- **What it does:** Open-source Texas hold'em and short-deck GTO solver with a GUI, a console version and JSON strategy dumps. The author says results are aligned with PioSOLVER and points to a faster TexasSolverGPU variant.
- **Good at:** Free desktop postflop solving on Windows, macOS and Linux.
- **Weak at:** Uses more memory than PioSOLVER in the author's own benchmark (about 1.6 GB versus 0.5 GB on a flop test); intermittent crashes on some boards; slow multithreading on Linux reported.
- **What people say:** Open issues (87) include intermittent crashes on 4-card boards, impossible combos in dumped results, Windows DLL and multi-size bug reports, and requests for preflop solving like HRC.
- **Links:** [Repo](https://github.com/bupticybee/TexasSolver)
- **Discussion:** [1](https://github.com/bupticybee/TexasSolver/issues)
- **Popularity:** 2,631 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35940458) · [2](https://github.com/bupticybee/TexasSolver/issues/120) · [3](https://github.com/bupticybee/TexasSolver/issues/102) · [4](https://github.com/bupticybee/TexasSolver/issues/197)

### Desktop Postflop

**tool-app** · by community (b-inary) · needs about 2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2022 · stale

- **What it does:** Desktop version of the same open postflop solver, without the browser memory limits. Development suspended.
- **Good at:** Larger solves than the browser version on a PC with enough RAM.
- **Weak at:** No longer developed.
- **Links:** [Repo](https://github.com/b-inary/desktop-postflop)
- **Popularity:** 359 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Desktop Postflop is a free, open-source GTO solver for Texas hold'em poker.” [source](https://github.com/b-inary/desktop-postflop)
- **Discussions that name it:** [1](https://github.com/b-inary/desktop-postflop/issues/1) · [2](https://github.com/b-inary/desktop-postflop/issues/8) · [3](https://github.com/b-inary/desktop-postflop/issues/27) · [4](https://github.com/b-inary/desktop-postflop/issues/7)

### DouZero

**neural-model** · by Kuaishou (kwai) · unknown params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2021 · stale

- **What it does:** Self-play deep reinforcement learning agent for the card game Dou Dizhu, released with pretrained baseline models and a pip package. Evaluation runs on CPU; training was designed for GPUs.
- **Good at:** A playable Dou Dizhu AI that runs on a normal PC.
- **Weak at:** Training needs multiple GPUs or long runs; CPU-only training and Windows GPU actors are problematic.
- **What people say:** Open issues (33) ask about zero frames per second in training, slow multi-GPU training, GPU memory filling up, running on Colab and requests for pretrained models.
- **Links:** [Repo](https://github.com/kwai/DouZero)
- **Discussion:** [1](https://github.com/kwai/DouZero/issues)
- **Popularity:** 4,704 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “DouZero is a reinforcement learning framework for DouDizhu (斗地主), the most popular card game in China.” [source](https://github.com/kwai/DouZero)

### postflop-solver

**library** · by community (b-inary) · needs about 2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2022 · stale

- **What it does:** Rust library for solving Texas hold'em postflop spots using Discounted CFR, with multithreading and optional 16-bit compression. Development was suspended in October 2023 by its author.
- **Good at:** Fast open-source postflop solving; the engine behind the browser and desktop apps.
- **Weak at:** No longer developed; no preflop solving; memory grows quickly with large trees.
- **What people say:** The most-discussed issue is the announcement that development is suspended. Others ask for a GPU version, releasing RAM after solving and a Pot-Limit Omaha extension, and a community trainer was built on top of it.
- **Links:** [Repo](https://github.com/b-inary/postflop-solver)
- **Discussion:** [1](https://github.com/b-inary/postflop-solver/issues)
- **Popularity:** 386 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/b-inary/postflop-solver/issues/33) · [2](https://github.com/b-inary/postflop-solver/issues/14)

### ReBeL (Liar's Dice)

**neural-model** · by Meta AI Research · unknown params · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2020 · stale

- **What it does:** Self-play reinforcement learning plus search for imperfect-information games; the public repo covers Liar's Dice only. It was archived in November 2024.
- **Good at:** Reference code for combining learning with CFR search.
- **Weak at:** Only Liar's Dice; training is CPU heavy (an example uses 60 CPU threads) and CFR-based training is slow.
- **Research note (no link, unverified):** Repo is archived and read-only.
- **Links:** [Repo](https://github.com/facebookresearch/rebel)
- **Popularity:** 702 GitHub stars · licence on record: Apache-2.0

### WASM Postflop

**tool-app** · by community (b-inary) · needs about 2 GB of memory (estimate) · runs on browser, cpu · licence: AGPL-3.0 · released 2022 · stale

- **What it does:** Free browser-based GTO solver for Texas hold'em using WebAssembly, multithreading and Discounted CFR. The author benchmarked it at about 1.25 GB for a 32-bit float tree and 660 MB for 16-bit mode.
- **Good at:** Free, zero-install postflop solving.
- **Weak at:** Development suspended; limited by browser memory; no server mode or export.
- **What people say:** Open issues ask for import, export of results, running the engine on a server and a donation link; one reports a source build error.
- **Links:** [Repo](https://github.com/b-inary/wasm-postflop)
- **Discussion:** [1](https://github.com/b-inary/wasm-postflop/issues)
- **Popularity:** 607 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “WASM Postflop is a free, open-source GTO solver for Texas hold'em poker that works on web browsers.” [source](https://github.com/b-inary/wasm-postflop)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=41012925) · [2](https://github.com/b-inary/wasm-postflop/issues/11) · [3](https://github.com/b-inary/wasm-postflop/issues/4) · [4](https://github.com/b-inary/wasm-postflop/issues/18) · [5](https://github.com/b-inary/wasm-postflop/issues/15) · [6](https://github.com/b-inary/wasm-postflop/issues/3)

## Where to watch

- github.com/b-inary
- github.com/google-deepmind/open_spiel
- r/poker
- r/GTO
- r/MachineLearning
- arXiv cs.GT
