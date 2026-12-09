# Game-tree search engines (chess, Go)

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 43 entries · maturity: mature · researched 2026-12-02*

Play board games by searching move trees (alpha-beta or Monte Carlo tree search) guided by a small evaluation network or handcrafted rules, and ship with GUI protocols (UCI, GTP) so any front-end can drive them.

**Uses:** Chess and Go analysis, training and sparring partners; Engine-vs-engine testing and tournaments; Bots for Lichess and other servers; Variant games: xiangqi, shogi, Chess960 and fairy chess; Reference code for research on search and self-play

## State of play

Stockfish (alpha-beta search with a small NNUE evaluation net that runs on a CPU) and Lc0 (AlphaZero-style MCTS with a transformer or CNN policy/value network that wants a GPU) are the two reference chess engines; Stockfish 19 was tagged in September 2026. A busy field of open NNUE engines (Berserk, Viridithas, Stormphrax, Reckless, Caissa) trains its nets on its own self-play data with the bullet trainer, and Stockfish derivatives cover variants (Fairy-Stockfish, Pikafish for xiangqi, YaneuraOu for shogi). In Go, KataGo is the live, well-documented engine with human-style and CPU options; Leela Zero is no longer updated and GNU Go and Pachi are the lightweight classics. Everything is tiny by LLM standards: a strong chess engine plus net fits in well under 1 GB, and even the biggest published Lc0 networks need about 4 GB of GPU memory. Open questions are mostly licence and ethics rather than capability: Ethereal went commercial with NNUE, Lc0 network redistribution terms are still being asked about, and Stockfish contributors debate better ways to limit playing strength.

## What's still missing

Reliable GNU Backgammon, checkers and Scrabble engine coverage was thin because the web-search quota ran out; GNU Go was listed from prior knowledge. Engine licences for network files (Lc0 nets) remain unclear.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Alexandria](#alexandria) | classical-method | 0.1 GB | ≤16 GB | cpu, phone | GPL-3.0 | active |
| [Berserk](#berserk) | tool-app | 0.2 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Caissa](#caissa) | tool-app | 0.2 GB | ≤16 GB | cpu | MIT | active |
| [DeepLearningShogi (dlshogi)](#deeplearningshogi-dlshogi) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | GPL-3.0 | active |
| [Edax](#edax) | tool-app | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [Egaroucid](#egaroucid) | classical-method | 0.1 GB | ≤16 GB | cpu, browser | GPL-3.0 | active |
| [En Croissant](#en-croissant) | tool-app | 0.3 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Fairy-Stockfish](#fairy-stockfish) | tool-app | 0.2 GB | ≤16 GB | cpu, browser | GPL-3.0 | active |
| [fastchess and cutechess](#fastchess-and-cutechess) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT (fastchess); GPL-3.0 (cutechess) | active |
| [GNU Backgammon (gnubg)](#gnu-backgammon-gnubg) | tool-app | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [Integral](#integral) | classical-method | 0.1 GB | ≤16 GB | cpu | No licence file detected by GitHub; check before reuse | active |
| [KataGo](#katago) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT-style custom licence (copyright 2025 David J Wu; third-party libraries keep their own licences; GitHub shows no SPDX id) | active |
| [KaTrain](#katrain) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Lc0 networks (BT4, BT3, T-series)](#lc0-networks-bt4-bt3-t-series) | neural-model | 1.6 GB | ≤16 GB | cpu, nvidia, amd, apple | Not stated on the networks page; users have opened discussions asking for the redistribution terms of specific nets | active |
| [Leela Chess Zero (Lc0)](#leela-chess-zero-lc0) | tool-app | 1.6 GB | ≤16 GB | cpu, nvidia, amd, apple | GPL-3.0 | active |
| [Macondo](#macondo) | tool-app | 1 GB | ≤16 GB | cpu, nvidia | GPL-3.0 | active |
| [mctx](#mctx) | library | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [Obsidian](#obsidian) | classical-method | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [OpenSpiel](#openspiel) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [Pachi](#pachi) | tool-app | 0.2 GB | ≤16 GB | cpu, nvidia | GPL-2.0 (Autotest framework MIT) | active |
| [Pgx](#pgx) | library | ? | ? | nvidia, cpu | Apache-2.0 | maintained |
| [Pikafish](#pikafish) | tool-app | 0.2 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [python-chess](#python-chess) | library | 50 MB | ≤16 GB | cpu | GPL-3.0-or-later | active |
| [Rapfi](#rapfi) | classical-method | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Reckless](#reckless) | tool-app | 0.2 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [RubiChess](#rubichess) | classical-method | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Sabaki](#sabaki) | tool-app | 0.3 GB | ≤16 GB | cpu | MIT | active |
| [Seer](#seer) | classical-method | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | maintained |
| [Stockfish](#stockfish) | tool-app | 0.2 GB | ≤16 GB | cpu, apple, phone, browser | GPL-3.0 | active |
| [Stormphrax](#stormphrax) | tool-app | 0.2 GB | ≤16 GB | cpu, apple | GPL-3.0 | active |
| [Sunfish](#sunfish) | tool-app | 50 MB | ≤16 GB | cpu, browser | See repo LICENSE (GitHub does not detect an SPDX id) | maintained |
| [Syzygy endgame tablebases](#syzygy-endgame-tablebases) | classical-method | 0.1 GB | ≤16 GB | cpu | Free data; no SPDX id (probing code is separately licensed, for example Fathom under MIT) | active |
| [TexasSolver](#texassolver) | classical-method | 4 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [Viridithas](#viridithas) | tool-app | 0.2 GB | ≤16 GB | cpu | AGPL-3.0 for code after v20; MIT up to v20.0.0; embedded networks CC0 | active |
| [YaneuraOu](#yaneuraou) | tool-app | 0.5 GB | ≤16 GB | cpu | GPL-3.0 | active |
| [Connect Four solver (Pascal Pons)](#connect-four-solver-pascal-pons) | classical-method | 0.1 GB | ≤16 GB | cpu | AGPL-3.0 | stale |
| [Ethereal](#ethereal) | tool-app | 0.2 GB | ≤16 GB | cpu | GPL-3.0 in the repository, but the README says Ethereal became commercial with the NNUE release and a copy must be purchased; check before relying on either | stale |
| [GNU Go](#gnu-go) | tool-app | 50 MB | ≤16 GB | cpu | GPL-3.0 | stale |
| [Koivisto](#koivisto) | classical-method | 0.1 GB | ≤16 GB | cpu | GPL-3.0 | stale |
| [Leela Zero](#leela-zero) | tool-app | 1 GB | ≤16 GB | cpu, nvidia, amd | GPL-3.0-or-later with an extra permission for NVIDIA CUDA, cuDNN and TensorRT | superseded |
| [Minigo](#minigo) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | stale |
| [postflop-solver](#postflop-solver) | library | 2 GB | ≤16 GB | cpu | AGPL-3.0 | stale |
| [searchless_chess (DeepMind)](#searchless_chess-deepmind) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Code Apache-2.0; weights CC-BY-4.0; datasets CC0 and CC-BY-4.0 | stale |

## Entries

### Alexandria

**classical-method** · by Zuppa and PGG106 · NNUE params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone · licence: GPL-3.0 · released 2022-05 · active

- **What it does:** Open UCI engine with a NNUE evaluation, actively developed and used as a teaching and testing base.
- **Good at:** Strong and portable; builds for ARM and Android requested.
- **Weak at:** Build errors on new compilers and Arm64 macOS crashes show in the tracker.
- **What people say:** Issues are mostly build, GUI-compat and platform reports (Arm64 macOS crash, Android build).
- **Links:** [Repo](https://github.com/PGG106/Alexandria)
- **Discussion:** [1](https://github.com/PGG106/Alexandria/issues/576) · [2](https://github.com/PGG106/Alexandria/issues/626)
- **Popularity:** 154 GitHub stars · licence on record: GPL-3.0

### Berserk

**tool-app** · by Jay Honnold · NNUE (16 king buckets plus threat inputs) params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2021 · active

- **What it does:** UCI chess engine in C with an NNUE trained with the bullet trainer (earlier networks used the author's own trainers); release tag 14 on 2026-05-24; built with make pgo CC=clang.
- **Good at:** Compact, readable C code; competitive with the top open engines; frequent TCEC and CCC participant.
- **Weak at:** Needs compiling or a prebuilt binary for your CPU; the older Berserk trainer is deprecated.
- **What people say:** Complaints center on regressions: a time-management problem in 11.1 that cost the author games they would otherwise win, a version 13 that misses a win that 12.1 finds, and a Windows console that stayed silent until a key was pressed.
- **Links:** [Repo](https://github.com/jhonnold/berserk)
- **Discussion:** [1](https://github.com/jhonnold/berserk/issues/485) · [2](https://github.com/jhonnold/berserk/issues/565) · [3](https://github.com/jhonnold/berserk/issues/518)
- **Popularity:** 304 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/jhonnold/berserk/issues/488)

### Caissa

**tool-app** · by Michal Witanowski · NNUE-style net with 32 king buckets params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021 · active

- **What it does:** UCI engine in C++20 supporting chess, Fischer Random and Double Fischer Random; networks (.pnn files) are trained by the author's own CUDA trainer on self-play data and swapped at runtime via EvalFile; Syzygy up to 7 pieces.
- **Good at:** Permissive MIT licence; builds for BMI2, AVX2, AVX-512, POPCNT and ARM NEON.
- **Weak at:** Single-author project.
- **What people say:** Users have reported a Linux compile failure from the source, and a Windows log warning that appeared while the engine still ran. One reader asked about the license terms for the neural network files, another shared an Android build workflow, and a CuteChess game ended on a connection stall.
- **Links:** [Repo](https://github.com/Witek902/Caissa)
- **Discussion:** [1](https://github.com/Witek902/Caissa/issues/2) · [2](https://github.com/Witek902/Caissa/issues/14) · [3](https://github.com/Witek902/Caissa/issues/30) · [4](https://github.com/Witek902/Caissa/issues/29) · [5](https://github.com/Witek902/Caissa/issues/3)
- **Popularity:** 122 GitHub stars · licence on record: MIT

### DeepLearningShogi (dlshogi)

**neural-model** · by Tadao Yamaoka · ResNet-style params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: GPL-3.0 · released 2017-04 · active

- **What it does:** Shogi engine combining a policy-value network with MCTS, alongside the NNUE-based YaneuraOu family.
- **Good at:** Strong shogi engine with open training code.
- **Weak at:** Needs a GPU for best strength; Japanese-language documentation.
- **What people say:** The comments are GitHub issue reports from users running dlshogi. One user saw random crashes mid-game with two V100 GPUs against YaneuraOu, roughly once per game. Another found the Shogidokoro app on Mac failed to start because dlshogi did not support the USI_Hash option, and a third suspected the DataLoader gave different training losses than the older training script.
- **Links:** [Repo](https://github.com/TadaoYamaoka/DeepLearningShogi)
- **Discussion:** [1](https://github.com/TadaoYamaoka/DeepLearningShogi/issues/10) · [2](https://github.com/TadaoYamaoka/DeepLearningShogi/issues/81) · [3](https://github.com/TadaoYamaoka/DeepLearningShogi/issues/39)
- **Popularity:** 243 GitHub stars · licence on record: GPL-3.0

### Edax

**tool-app** · by Richard Delorme and contributors · evaluation weights file (data/eval.dat) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2013 · maintained

- **What it does:** Othello (Reversi) engine with bitboards, multithreading, midgame evaluation, opening-book learning, a text interface and GGS support; version 4.6 drops assembly in favour of intrinsics and requires 64-bit with popcount.
- **Good at:** Very strong Othello analysis on a normal PC; opening book learning.
- **Weak at:** Needs the eval.dat weights beside the executable; Othello only.
- **What people say:** Othello players point to Edax as a stronger opponent than simple bots, and a reader planned to try it. A Mac user reported that the Linux executable gave an exec format error and that building from source with clang was needed.
- **Links:** [Repo](https://github.com/abulmo/edax-reversi)
- **Discussion:** [1](https://news.ycombinator.com/item?id=12778400) · [2](https://news.ycombinator.com/item?id=12785269) · [3](https://github.com/abulmo/edax-reversi/issues/11)
- **Popularity:** 156 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/abulmo/edax-reversi/issues/51)

### Egaroucid

**classical-method** · by Takuto Yamana (Nyanyan) · pattern-based eval params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: GPL-3.0 · released 2021-12 · active

- **What it does:** Othello/Reversi engine with a learned pattern evaluation, desktop and web versions.
- **Good at:** Very strong Othello play with a friendly GUI; web build available.
- **Weak at:** Single-game; evaluation retrains iterate continuously.
- **What people say:** The issue tracker is dominated by long threads on evaluation function updates and overfitting, showing steady data-driven tuning.
- **Links:** [Repo](https://github.com/Nyanyan/Egaroucid)
- **Discussion:** [1](https://github.com/Nyanyan/Egaroucid/issues/151) · [2](https://github.com/Nyanyan/Egaroucid/issues/210)
- **Popularity:** 181 GitHub stars · licence on record: GPL-3.0

### En Croissant

**tool-app** · by Francisco Salgueiro · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2023 · active

- **What it does:** Cross-platform (Tauri) chess GUI: stores and analyses Lichess and chess.com games, multi-engine analysis with any UCI engine, repertoire training with spaced repetition and simple engine management.
- **Good at:** A modern local front-end for Stockfish, Lc0, Viridithas and Maia.
- **Weak at:** Many open issues; Maia needs manual engine setup.
- **What people say:** A Maia-3 user posted their En Croissant engine config, showing it is the GUI people reach for.
- **Links:** [Repo](https://github.com/franciscoBSalgueiro/en-croissant)
- **Discussion:** [1](https://github.com/CSSLab/maia3/issues/15)
- **Popularity:** 2,086 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49641104) · [2](https://news.ycombinator.com/item?id=46086639) · [3](https://github.com/franciscoBSalgueiro/en-croissant/issues/123) · [4](https://github.com/franciscoBSalgueiro/en-croissant/issues/771)

### Fairy-Stockfish

**tool-app** · by Fabian Fichter and contributors · NNUE for chess; handcrafted for most variants params · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: GPL-3.0 · released 2018 · active

- **What it does:** Stockfish-derived engine for chess variants and chess-like games (xiangqi, shogi, janggi, makruk, S-Chess, crazyhouse, bughouse and user-defined rules), speaking UCI, UCCI, USI, UCI-cyclone and CECP/XBoard.
- **Good at:** One engine for dozens of variants; powers play on pychess, lishogi and Lichess variant bots; user-defined rules via a config file.
- **Weak at:** No GUI; the last tagged release is old (fairy_sf_14, 2021) even though the repo is still pushed to, so many people build from source.
- **What people say:** Users value its breadth of variants and language bindings. Requests include Xiangqi rank numbering that matches the 0-9 UCI convention used by Cyclone, and support for more variants such as Gemini and Cambodian chess. A pull request exposes game-end checks in ffish.js.
- **Links:** [Repo](https://github.com/fairy-stockfish/Fairy-Stockfish)
- **Discussion:** [1](https://github.com/fairy-stockfish/Fairy-Stockfish/issues/194) · [2](https://github.com/fairy-stockfish/Fairy-Stockfish/issues/173) · [3](https://github.com/fairy-stockfish/Fairy-Stockfish/issues/39) · [4](https://github.com/fairy-stockfish/Fairy-Stockfish/pull/362)
- **Popularity:** 941 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Fairy-Stockfish is a chess variant engine derived from Stockfish designed for the support of fairy chess variants and easy extensibility with more games.” “The goal of the project is to create an engine supporting a large variety of chess-like games, equipped with the powerful search of Stockfish.” [source](https://github.com/fairy-stockfish/Fairy-Stockfish)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47694310)

### fastchess and cutechess

**tool-app** · by Disservin; cutechess community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT (fastchess); GPL-3.0 (cutechess) · released 2023 · active

- **What it does:** Command-line tournament managers that run engine-versus-engine matches; fastchess is C++17, scales to hundreds of threads, includes a UCI compliance checker and a quick two-engine mode; cutechess is the older GUI/CLI/library.
- **Good at:** Testing and tuning engines, running gauntlets and comparing nets.
- **Weak at:** Setup needs books and time controls to be meaningful.
- **What people say:** Engine testers reported fastchess stalling after playouts when running fixed-node time controls. Pull requests add opening names and ECO codes to PGN output and fix increment handling to match cutechess and FIDE rules.
- **Links:** [Repo](https://github.com/Disservin/fastchess)
- **Discussion:** [1](https://github.com/Disservin/fastchess/issues/981) · [2](https://github.com/Disservin/fastchess/pull/895) · [3](https://github.com/Disservin/fastchess/pull/633)
- **Popularity:** 258 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Disservin/fastchess/pull/601) · [2](https://github.com/Disservin/fastchess/pull/989)

### GNU Backgammon (gnubg)

**tool-app** · by GNU project · small NN params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 1999 · maintained

- **What it does:** Backgammon engine and analyser with a neural-network evaluation, the open standard for backgammon analysis.
- **Good at:** Match and money-game analysis at expert level; bearoff databases.
- **Weak at:** Old GUI.
- **Research note (no link, unverified):** Recommended on backgammon forums as the free analyser. Not verified by thread.
- **Links:** [Home](https://www.gnu.org/software/gnubg/)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=13322673) · [2](https://news.ycombinator.com/item?id=1380061)

### Integral

**classical-method** · by Aron Petkovski · NNUE params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: No licence file detected by GitHub; check before reuse · released 2023-10 · active

- **What it does:** Neural-network UCI chess engine in C++.
- **Good at:** Strong play from a compact code base.
- **Weak at:** Unclear licence; small community.
- **What people say:** Users reported illegal moves in Arena with an early 2.0 build, and MinGW builds on Windows hit linker errors. Android users asked for an APK, and a contributor shared makefile changes that cross-compile for Android.
- **Links:** [Repo](https://github.com/aronpetko/integral)
- **Discussion:** [1](https://github.com/aronpetko/integral/issues/5) · [2](https://github.com/aronpetko/integral/issues/160) · [3](https://github.com/aronpetko/integral/issues/231) · [4](https://github.com/aronpetko/integral/issues/250)
- **Popularity:** 149 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “Integral implements the widely adopted negamax search approach with alpha-beta pruning, and alongside it the various search heuristics that it enables.” [source](https://github.com/aronpetko/integral)
- **Discussions that name it:** [1](https://github.com/aronpetko/integral/pull/216)

### KataGo

**tool-app** · by David Wu (lightvector) and the KataGo community · nets from ~10 blocks/384 channels to 40 blocks/768 channels params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT-style custom licence (copyright 2025 David J Wu; third-party libraries keep their own licences; GitHub shows no SPDX id) · released 2019 · active

- **What it does:** Go engine trained AlphaZero-style with many enhancements; estimates score and territory, not just win rate; supports handicap games, multiple board sizes and rules, and the JSON analysis engine. Backends include OpenCL, CUDA, TensorRT, ROCm, ONNX and a CPU-only Eigen build; v1.18.2 was released 2026-08-30; distributed training is ongoing at katagotraining.org.
- **Good at:** The strongest open Go engine; runs on modest GPUs or CPU with small nets (b10c384 ships inside KaTrain); great analysis and human-style play via the human SL net.
- **Weak at:** Setup choices (backend, net) confuse beginners; the biggest nets want a real GPU.
- **What people say:** Threads show demand for an Android binary (long-running issue where a user built one for a Go app), a 'strong 10b net' that people shared and benchmarked against Leela Zero, ROCm and MIGraphX pull requests for AMD, and macOS Metal support.
- **Links:** [Repo](https://github.com/lightvector/KataGo) · [Home](https://katagotraining.org/)
- **Discussion:** [1](https://github.com/lightvector/KataGo/issues/321) · [2](https://github.com/lightvector/KataGo/issues/88) · [3](https://github.com/lightvector/KataGo/pull/1235)
- **Popularity:** 5,326 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “KataGo was trained using an AlphaZero-like process with many enhancements and improvements, and is capable of reaching top levels rapidly and entirely from scratch with no outside data, improving only via self-play.” [source](https://github.com/lightvector/KataGo)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50603665)

### KaTrain

**tool-app** · by Sander Land · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2019 · active

- **What it does:** Desktop Go review and play tool using KataGo: finds the costliest moves, instant feedback, SGF reviews and several opponent styles including a calibrated rank bot and human-like bots using a separate model. Ships with KataGo and the b10c384h6nbt model.
- **Good at:** The easiest way to try KataGo with handicaps and teaching features.
- **Weak at:** Some downloads need manual selection of CPU-only builds.
- **What people say:** Go players call it a good front end for KataGo, with a pip install that makes setup easy and move-by-move review of whole games. Packaging is a complaint, since its Kivy dependency is hard to package and upgrade on rolling-release Linux distributions, and users have asked for rank-calibrated AI settings.
- **Links:** [Repo](https://github.com/sanderland/katrain)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39973470) · [2](https://news.ycombinator.com/item?id=23490853) · [3](https://news.ycombinator.com/item?id=40895852) · [4](https://github.com/sanderland/katrain/issues/44)
- **Popularity:** 2,562 GitHub stars

### Lc0 networks (BT4, BT3, T-series)

**neural-model** · by LCZero community · 256x10 to 1024x15 (filters x blocks) params · needs about 1.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Not stated on the networks page; users have opened discussions asking for the redistribution terms of specific nets · released 2023 · active

- **What it does:** The weights Lc0 plays with. The best-networks page lists BT4 (1024x15, about 365 MB, about 4 GB GPU memory), BT3 and T82 (768x15), t3 and T1 (512x15, about 140-155 MB, about 1.8 GB) and T1-256x10-distilled (about 30-40 MB, about 1.6 GB) for small GPU or CPU.
- **Good at:** Choosing a net to match your hardware: the small distilled nets suit CPU or a weak GPU; the largest transformer nets give the best play.
- **Weak at:** Licence terms for redistributing individual nets are unclear in the public discussions; some GUIs need ONNX-converted versions.
- **What people say:** Hugging Face holds community mirrors of BT4, BT3 and T82 nets. Discussion titles #2430 and #2493 show people asking whether they can redistribute T1-256x10 and a T70 net in a browser chess site.
- **Links:** [Hugging Face](https://huggingface.co/shermansiu/lc0_BT4-1024x15x32h-swa-6147500) · [Home](https://lczero.org/play/networks/bestnets/)
- **Discussion:** [1](https://github.com/LeelaChessZero/lc0/discussions)
- **Popularity:** 442 recent downloads · licence on record: gpl-3.0

### Leela Chess Zero (Lc0)

**tool-app** · by LCZero community · networks from ~10M to a few hundred M params · needs about 1.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 · released 2018 · active

- **What it does:** UCI chess engine that uses a neural network (policy plus value) with Monte Carlo tree search, AlphaZero-style, trained by distributed self-play. Backends include CUDA, ONNX/DirectX12, OpenCL and CPU; v0.32.1 is the latest tagged release (November 2025).
- **Good at:** Positional and strategic play; the same engine runs the Maia human-like networks; works on a modest GPU, and the smallest listed network is only about 30-40 MB.
- **Weak at:** Wants a GPU for good speed; building from source needs Meson and a backend library; macOS installs have given users trouble.
- **What people say:** Discussions are about picking a build for a non-GPU Windows machine, a request for docs on plugging in a different network, an Apple M3 install failure, and licence questions for redistributing specific networks. The best-networks page advises the largest net your hardware can hold and suggests a smaller minibatch if the GPU runs out of memory.
- **Links:** [Repo](https://github.com/LeelaChessZero/lc0) · [Home](https://lczero.org)
- **Discussion:** [1](https://github.com/LeelaChessZero/lc0/discussions)
- **Popularity:** 3,305 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50728555) · [2](https://news.ycombinator.com/item?id=49642110)

### Macondo

**tool-app** · by Cesar Del Solar and contributors · optional small ONNX policy nets params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 · released unknown · active

- **What it does:** Crossword board-game solver in Go (Scrabble, Words with Friends, Lexulous) with a move generator, Monte Carlo simulation and endgame solver; an optional neural network runs on ONNX Runtime on CPU or Triton on GPU, with models downloaded from Hugging Face.
- **Good at:** Strong Scrabble bot and analyzer without any cloud dependency.
- **Weak at:** GPU route is not trivial to run locally; Go build with protobuf generation.
- **What people say:** One user compared move-generation approaches and found the suggested reordering much slower in their test. Another reported that the endgame solver ranked a play with a lower value above a higher one.
- **Links:** [Repo](https://github.com/domino14/macondo)
- **Discussion:** [1](https://github.com/domino14/macondo/issues/375) · [2](https://github.com/domino14/macondo/issues/429)
- **Popularity:** 100 GitHub stars · licence on record: GPL-3.0

### mctx

**library** · by Google DeepMind · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2022 · maintained

- **What it does:** Monte Carlo tree search in JAX, including AlphaZero and MuZero-style search, vectorised for accelerators.
- **Good at:** Fast batched MCTS inside JAX training loops.
- **Weak at:** JAX only; library, not a game engine.
- **What people say:** JAX users reported that Stochastic MuZero search produced invalid actions and outcomes, and asked about training with different simulation counts. A pull request adds the ability to continue search from a saved tree for AlphaZero-style use.
- **Links:** [Repo](https://github.com/google-deepmind/mctx)
- **Discussion:** [1](https://github.com/google-deepmind/mctx/issues/88) · [2](https://github.com/google-deepmind/mctx/issues/37) · [3](https://github.com/google-deepmind/mctx/pull/86)
- **Popularity:** 2,689 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-deepmind/mctx/issues/83)

### Obsidian

**classical-method** · by Gabriele Lombardo · NNUE params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2023-09 · maintained

- **What it does:** Open-source UCI chess engine using a NNUE evaluation network, a strong contributor to the Stockfish-alternative field.
- **Good at:** Strong play on a single CPU core; small binary.
- **Weak at:** Fewer features than Stockfish; no GPU; last push October 2025.
- **What people say:** One user asked how the engine's +1.00 evaluation maps to a win rate, which is a question about its score scale.
- **Links:** [Repo](https://github.com/gab8192/Obsidian)
- **Discussion:** [1](https://github.com/gab8192/Obsidian/issues/24)
- **Popularity:** 143 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Obsidian evaluates positions with a neural network trained on Lc0 data.” [source](https://github.com/gab8192/Obsidian)
- **Discussions that name it:** [1](https://github.com/gab8192/Obsidian/issues/17)

### OpenSpiel

**library** · by Google DeepMind · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2019 · active

- **What it does:** Collection of game environments and algorithms for RL and search/planning in n-player, zero-sum, cooperative and general-sum games with perfect or imperfect information, with a C++ core and Python API; includes CFR and other classic algorithms.
- **Good at:** Prototyping and comparing game-solving algorithms across many games.
- **Weak at:** A research framework, not a ready engine; hardware needs are not stated.
- **What people say:** Researchers point to it as a starting point for poker and CFR experiments. A contributor added a Battleship game meant to match an existing generator used in correlated-equilibrium papers.
- **Links:** [Repo](https://github.com/google-deepmind/open_spiel)
- **Discussion:** [1](https://news.ycombinator.com/item?id=28444012) · [2](https://github.com/google-deepmind/open_spiel/pull/376) · [3](https://news.ycombinator.com/item?id=34804408)
- **Popularity:** 5,635 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33823753) · [2](https://news.ycombinator.com/item?id=38710475)

### Pachi

**tool-app** · by Petr Baudis and contributors · optional small policy network params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-2.0 (Autotest framework MIT) · released 2007 · active

- **What it does:** Go program that is both a modular framework and an engine: MCTS with patterns and a policy network used at the root; release 12.90 dated 2026-04-15.
- **Good at:** Dan-level play on modest hardware including a Raspberry Pi with its network; tiny and hackable.
- **Weak at:** Clearly weaker than KataGo; the README's strength claims are dated.
- **What people say:** Mac Go users have named Pachi as an open-source opponent they can compile and play against in GoGui, alongside GnuGo and Fuego. A pull request reworking seki handling is a large patch that touches several branches.
- **Links:** [Repo](https://github.com/pasky/pachi)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9173015) · [2](https://news.ycombinator.com/item?id=9169716) · [3](https://github.com/pasky/pachi/pull/44)
- **Popularity:** 562 GitHub stars · licence on record: GPL-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9915807)

### Pgx

**library** · by Sotetsu Koyamada et al. · memory need unknown · runs on nvidia, cpu · licence: Apache-2.0 · released 2022-08 · maintained

- **What it does:** JAX-based collection of vectorised board-game environments (chess, Go, shogi, backgammon and more) for fast self-play.
- **Good at:** Very fast simulation of many games on GPU for RL research.
- **Weak at:** Environments only; no strong pre-trained players; last push March 2025.
- **Research note (no link, unverified):** Used as a drop-in for mctx-based self-play experiments.
- **Links:** [Repo](https://github.com/sotetsuk/pgx)
- **Popularity:** 663 GitHub stars · licence on record: Apache-2.0

### Pikafish

**tool-app** · by Pikafish community · NNUE params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2022 · active

- **What it does:** Free and strong UCI xiangqi (Chinese chess) engine derived from Stockfish, with its own Fishtest-style testing and a Discord community; release dated 2026-09-06.
- **Good at:** Xiangqi analysis and play on CPUs.
- **Weak at:** Xiangqi only; no GUI; needs a UCI-compatible xiangqi front-end.
- **What people say:** GUI authors report that it does not identify itself as a Xiangqi engine through UCI_Variant or UCCI, so a GUI cannot tell it apart. A Windows user had trouble matching the nnue file to the code. One pull request reports a speedup on AVX512F-only CPUs.
- **Links:** [Repo](https://github.com/official-pikafish/Pikafish)
- **Discussion:** [1](https://github.com/official-pikafish/Pikafish/issues/94) · [2](https://github.com/official-pikafish/Pikafish/issues/42) · [3](https://github.com/official-pikafish/Pikafish/pull/62)
- **Popularity:** 2,279 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49425904)

### python-chess

**library** · by Niklas Fiekas · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-3.0-or-later · released 2012 · active

- **What it does:** Python chess library: move generation and validation, FEN/EPD/SAN, PGN reading and writing, Polyglot opening books, Syzygy, Gaviota and ChessTB tablebases, and asyncio UCI/XBoard engine communication; supports many variants. Python 3.11 or newer.
- **Good at:** Gluing engines, datasets and bots together; the base for lichess-bot and many training pipelines.
- **Weak at:** GPL licence; pure Python, so not for engine internals.
- **What people say:** Users reading large lichess PGN databases found the parser slow. Other reports cover an invalid ponder move error during engine communication, and extra Date and Round headers appearing when writing PGN files that did not need them.
- **Links:** [Repo](https://github.com/niklasf/python-chess)
- **Discussion:** [1](https://github.com/niklasf/python-chess/issues/80) · [2](https://github.com/niklasf/python-chess/issues/570) · [3](https://github.com/niklasf/python-chess/issues/212)
- **Popularity:** 2,913 GitHub stars · licence on record: GPL-3.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “Detects checkmates, stalemates and draws by insufficient material.” [source](https://github.com/niklasf/python-chess)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48714503)

### Rapfi

**classical-method** · by dhbloo and contributors · NNUE-style params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2019-02 · active

- **What it does:** Gomoku/Renju engine with a mixed (pattern + small network) evaluation, used in Gomocup-style play.
- **Good at:** Among the strongest open Gomoku/Renju engines; runs on a normal CPU.
- **Weak at:** Documentation partly Chinese; GUI integration (Yixin-Board on Linux) asked about.
- **What people say:** Issues are in English and Chinese: custom rules requests, GUI integration, and an odd opening-position behaviour.
- **Links:** [Repo](https://github.com/dotb1ue/rapfi)
- **Discussion:** [1](https://github.com/dotb1ue/rapfi/issues/28) · [2](https://github.com/dotb1ue/rapfi/issues/16)
- **Popularity:** 315 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/dotb1ue/rapfi/pull/30) · [2](https://github.com/dotb1ue/rapfi/issues/39) · [3](https://github.com/dotb1ue/rapfi/issues/8)

### Reckless

**tool-app** · by Codedelivery service (community) · NNUE params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2023 · active

- **What it does:** Competitive Rust chess engine that appears in CCC and TCEC; versions run from v0.1.0 (May 2023) to v0.9.0 (March 2026) with AVX-512, AVX2 and generic builds; uses Fathom for Syzygy.
- **Good at:** Strong open engine in Rust with prebuilt binaries per CPU generation.
- **Weak at:** Needs Rust 1.88 or newer and Clang to build with tablebase support; AGPL.
- **Links:** [Repo](https://github.com/codedeliveryservice/Reckless)
- **Popularity:** 702 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/codedeliveryservice/Reckless/issues/987) · [2](https://github.com/codedeliveryservice/Reckless/pull/859) · [3](https://github.com/codedeliveryservice/Reckless/issues/849)

### RubiChess

**classical-method** · by Andreas Matthies · NNUE params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2017-07 · active

- **What it does:** Long-running UCI chess engine, later with NNUE evaluation.
- **Good at:** Very portable, builds for many platforms.
- **Weak at:** Not at Stockfish strength.
- **What people say:** Android users had trouble running Termux builds outside Termux and asked for static linking, and Mac users reported a clang build error. In cutechess round-robins, one tester saw illegal-move losses where the engine resubmitted the previous move.
- **Links:** [Repo](https://github.com/Matthies/RubiChess)
- **Discussion:** [1](https://github.com/Matthies/RubiChess/issues/480) · [2](https://github.com/Matthies/RubiChess/issues/316) · [3](https://github.com/Matthies/RubiChess/issues/99)
- **Popularity:** 227 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/Matthies/RubiChess/pull/428) · [2](https://github.com/Matthies/RubiChess/issues/199) · [3](https://github.com/Matthies/RubiChess/issues/239)

### Sabaki

**tool-app** · by Yichuan Shen · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: MIT · released 2015 · active

- **What it does:** Electron Go board and SGF editor that talks to GTP engines such as KataGo, with score estimation, guess mode and autoplay.
- **Good at:** A clean GUI for any GTP engine.
- **Weak at:** Electron footprint.
- **What people say:** Go players call it the most skinnable Go app, and it is a common front end for connecting KataGo or Leela Zero. Some say its Electron base shows in performance, and one streamer remarked on the slowdown during game reviews.
- **Links:** [Repo](https://github.com/SabakiHQ/Sabaki)
- **Discussion:** [1](https://news.ycombinator.com/item?id=24253911) · [2](https://news.ycombinator.com/item?id=24253088) · [3](https://news.ycombinator.com/item?id=16268550)
- **Popularity:** 2,804 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=29485136) · [2](https://news.ycombinator.com/item?id=24519425)

### Seer

**classical-method** · by Connor McMonigle · NNUE params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2020-06 · maintained

- **What it does:** UCI chess engine with a NNUE evaluation trained with its own pipeline.
- **Good at:** Strong engine with a documented training approach.
- **Weak at:** Single-author project.
- **Research note (no link, unverified):** Appears in engine-tournament lists as a mid-to-high open engine.
- **Links:** [Repo](https://github.com/connormcmonigle/seer-nnue)
- **Popularity:** 146 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Seer relies on a neural network estimating WDL probabilities for position evaluation.” [source](https://github.com/connormcmonigle/seer-nnue)
- **Discussions that name it:** [1](https://github.com/connormcmonigle/seer-nnue/pull/150) · [2](https://github.com/connormcmonigle/seer-nnue/issues/3) · [3](https://github.com/connormcmonigle/seer-nnue/issues/208) · [4](https://github.com/connormcmonigle/seer-nnue/issues/195)

### Stockfish

**tool-app** · by Stockfish community · NNUE net, tens of MB params · needs about 0.2 GB of memory (estimate) · runs on cpu, apple, phone, browser · licence: GPL-3.0 · released 2008 · active

- **What it does:** Free UCI chess engine derived from Glaurung 2.1: alpha-beta search plus an efficiently updatable neural network (NNUE) evaluation embedded in the binary. Tested continuously on the Fishtest distributed framework; Stockfish 19 was tagged on 2026-09-05.
- **Good at:** Fast on ordinary CPUs; tiny memory (hash size is adjustable); runs in browsers and on Android; endgame tablebase support; the default analysis engine for Lichess (via fishnet) and most GUIs.
- **Weak at:** Not a GUI by itself; built-in strength limiting is crude (a 'Better strength limiting' discussion is open); different feel from human play.
- **What people say:** Discussions show people asking about the Android APK and NNUE, GPL clarifications for web-worker and proprietary-app use, how to train another engine's NNUE on Stockfish-labelled positions, and a 'Rethink the Search' vision thread for a future version. A recent thread reports evaluations in a dev build feeling less stable than the previous release.
- **Links:** [Repo](https://github.com/official-stockfish/Stockfish) · [Home](https://stockfishchess.org)
- **Discussion:** [1](https://github.com/official-stockfish/Stockfish/discussions) · [2](https://github.com/official-stockfish/Stockfish/issues/2728)
- **Popularity:** 17,589 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9060372) · [2](https://news.ycombinator.com/item?id=8811446) · [3](https://github.com/official-stockfish/Stockfish/issues/2291)

### Stormphrax

**tool-app** · by Ciekce · NNUE trained from zero knowledge params · needs about 0.2 GB of memory (estimate) · runs on cpu, apple · licence: GPL-3.0 · released 2023 · active

- **What it does:** UCI engine with a focus on Chess960; its networks are trained from random weights on self-generated data and the author states it will never use third-party data. Builds exist for avx512, avx2-bmi2, zen2, Apple M1 and ARMv8.4; default hash is 64 MiB; v8.0.0 is dated 2026-06-27.
- **Good at:** Chess960; clean provenance for its networks; builds for many CPU families including Apple silicon.
- **Weak at:** Described by its author as work in progress.
- **What people say:** Users asked for non-AVX2 CPU support to be restored after it was dropped, and for an Android build so the engine can run in Android chess tournaments.
- **Links:** [Repo](https://github.com/Ciekce/Stormphrax)
- **Discussion:** [1](https://github.com/Ciekce/Stormphrax/issues/263) · [2](https://github.com/Ciekce/Stormphrax/issues/344)
- **Popularity:** 159 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/Ciekce/Stormphrax/pull/341) · [2](https://github.com/Ciekce/Stormphrax/issues/336) · [3](https://github.com/Ciekce/Stormphrax/issues/77)

### Sunfish

**tool-app** · by Thomas Ahle · n/a (hand-written evaluation tables) params · needs about 50 MB of memory (estimate) · runs on cpu, browser · licence: See repo LICENSE (GitHub does not detect an SPDX id) · released 2014 · maintained

- **What it does:** A complete chess engine in a few lines of Python, written to be read; plays via UCI and is popular for Lichess bot tutorials.
- **Good at:** Teaching, hacking and minimal bots; runs anywhere Python runs.
- **Weak at:** Weak next to any serious engine; slow.
- **What people say:** Readers value it as a small engine written to be read, but reports include a missing threefold-repetition draw that gives away wins, a confusing board printout with swapped colours, and an experimental NNUE version whose README did not match the folder layout.
- **Links:** [Repo](https://github.com/thomasahle/sunfish)
- **Discussion:** [1](https://github.com/thomasahle/sunfish/issues/7) · [2](https://github.com/thomasahle/sunfish/issues/53) · [3](https://github.com/thomasahle/sunfish/issues/97)
- **Popularity:** 3,321 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=8687273) · [2](https://news.ycombinator.com/item?id=8686995) · [3](https://news.ycombinator.com/item?id=8687105)

### Syzygy endgame tablebases

**classical-method** · by Ronald de Man · n/a (precomputed endgame data) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Free data; no SPDX id (probing code is separately licensed, for example Fathom under MIT) · released 2013 · active

- **What it does:** Perfect-play endgame databases (win/draw/loss and distance-to-zero) that engines probe at runtime through Fathom or python-chess; supported by Caissa up to 7 pieces.
- **Good at:** Exact endgame results with tiny RAM use because files are memory-mapped.
- **Weak at:** Disk space is the cost: the 6-piece sets are around 150 GB and 7-piece sets are far larger, so only 3-5 piece sets are casual-friendly (sizes from prior knowledge).
- **What people say:** Practitioners note the tables respect the 50-move rule but do not always give the fewest moves to mate, and that they ignore threefold repetition. One suggested a fast drive array to serve the 7-piece set.
- **Discussion:** [1](https://news.ycombinator.com/item?id=46792454) · [2](https://news.ycombinator.com/item?id=20779186)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=18624481)

### TexasSolver

**classical-method** · by Zhouyuxuan (bupticybee) · needs about 4 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2020-01 · active

- **What it does:** Open Texas hold-em postflop solver using counterfactual regret minimisation, a free alternative to commercial solvers.
- **Good at:** Free postflop solving with a GUI and console mode.
- **Weak at:** Memory grows with tree size; slow loading and unclear output format are recurring complaints.
- **What people say:** Issues show users asking about console solver speed, output format and building from source.
- **Links:** [Repo](https://github.com/bupticybee/TexasSolver)
- **Discussion:** [1](https://github.com/bupticybee/TexasSolver/issues/102) · [2](https://github.com/bupticybee/TexasSolver/issues/197)
- **Popularity:** 2,631 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=35940458)

### Viridithas

**tool-app** · by Cosmo Bobak · NNUE params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 for code after v20; MIT up to v20.0.0; embedded networks CC0 · released 2022 · active

- **What it does:** UCI engine in Rust, started in April 2022, with networks trained on its own games and rescored positions, using the bullet trainer since v11; Syzygy tablebases through Fathom; release v20.0.0 on 2026-06-27.
- **Good at:** Rust code base; CC0 networks you can reuse freely; works in En Croissant and Nibbler.
- **Weak at:** Licence changed from MIT to AGPL-3.0 after v20.0.0; the README says networks are self-play only but the history includes Lichess Elite positions rescored by the engine.
- **What people say:** A tournament runner asks for an Android build, and another user asks for a UCI Hash option because the engine uses a fixed large hash. One report says version 19.0.1 fails to compile on Windows because an embedded network file is missing, and a bug report says the threadpool has a use-after-drop that segfaults.
- **Links:** [Repo](https://github.com/cosmobobak/viridithas)
- **Discussion:** [1](https://github.com/cosmobobak/viridithas/issues/436) · [2](https://github.com/cosmobobak/viridithas/issues/5) · [3](https://github.com/cosmobobak/viridithas/issues/403) · [4](https://github.com/cosmobobak/viridithas/issues/369)
- **Popularity:** 267 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47050391) · [2](https://github.com/cosmobobak/viridithas/issues/4)

### YaneuraOu

**tool-app** · by yaneurao and contributors · NNUE params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2015 · active

- **What it does:** USI shogi engine whose NNUE evaluation ancestor inspired the Stockfish NNUE move; version 9.40 was released in June 2026.
- **Good at:** Strong open shogi engine on ordinary CPUs; educational code base.
- **Weak at:** Shogi only; documentation is largely Japanese.
- **What people say:** Shogi users discuss its tsume (mate-search) and opening-book tools. One issue reports that mate search returns no mate for positions that are mate, and another reports odd principal variations when using a dlshogi model.
- **Links:** [Repo](https://github.com/yaneurao/YaneuraOu)
- **Discussion:** [1](https://github.com/yaneurao/YaneuraOu/issues/116) · [2](https://github.com/yaneurao/YaneuraOu/pull/115) · [3](https://github.com/yaneurao/YaneuraOu/issues/276) · [4](https://github.com/yaneurao/YaneuraOu/pull/39)
- **Popularity:** 708 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=32210293) · [2](https://github.com/yaneurao/YaneuraOu/pull/41)

### Connect Four solver (Pascal Pons)

**classical-method** · by Pascal Pons · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2016-05 · stale

- **What it does:** Perfect-play solver for Connect Four with a famous step-by-step tutorial on alpha-beta and bitboards.
- **Good at:** Exact solving of any position; excellent teaching material.
- **Weak at:** Single game; no changes since 2021.
- **Research note (no link, unverified):** Widely cited as the tutorial on writing a strong solver.
- **Links:** [Repo](https://github.com/PascalPons/connect4)
- **Popularity:** 333 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/PascalPons/connect4/issues/3) · [2](https://github.com/PascalPons/connect4/issues/10) · [3](https://github.com/PascalPons/connect4/issues/9)

### Ethereal

**tool-app** · by Andrew Grant · NNUE params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 in the repository, but the README says Ethereal became commercial with the NNUE release and a copy must be purchased; check before relying on either · released 2018 · stale

- **What it does:** Alpha-beta UCI engine by the author of OpenBench; aims to be both strong and a readable reference for other authors.
- **Good at:** Clean reference code; OpenBench is a widely used Fishtest-style testing tool from the same author.
- **Weak at:** Licence situation is confusing; last repo push August 2024.
- **Research note (no link, unverified):** Credited by other engines (Viridithas lists it); the commercial switch was explained in the README as due to rising training costs.
- **Links:** [Repo](https://github.com/AndyGrant/Ethereal)
- **Popularity:** 446 GitHub stars · licence on record: GPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Ethereal is a UCI-compliant chess engine operating under the alpha-beta framework, paired with a Neural Network for positional evaluations.” [source](https://github.com/AndyGrant/Ethereal)

### GNU Go

**tool-app** · by GNU Project · n/a (pattern and rule based) params · needs about 50 MB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 1999 · stale

- **What it does:** The classic free Go program using hand-written pattern databases and reading, speaking GTP. Listed from prior knowledge; the project page could not be fetched.
- **Good at:** Instant on any hardware; good baseline for beginners and bot testing.
- **Weak at:** Far weaker than neural engines; no major release for many years.
- **What people say:** No community discussion linked yet.

### Koivisto

**classical-method** · by Luecx · NNUE params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 · released 2020-05 · stale

- **What it does:** UCI chess engine with a NNUE evaluation by the author of the CudAD trainer.
- **Good at:** Historically strong; the trainer lineage is reused by others.
- **Weak at:** Repository inactive since mid-2024.
- **Research note (no link, unverified):** Treated as a milestone of the NNUE wave.
- **Links:** [Repo](https://github.com/Luecx/Koivisto)
- **Popularity:** 168 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/Luecx/Koivisto/issues/47) · [2](https://github.com/Luecx/Koivisto/issues/190)

### Leela Zero

**tool-app** · by Gian-Carlo Pascutto and community · any (40-block reference, 12-block mini) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: GPL-3.0-or-later with an extra permission for NVIDIA CUDA, cuDNN and TensorRT · released 2017 · superseded

- **What it does:** A faithful open reimplementation of AlphaGo Zero (MCTS without rollouts, residual network) speaking GTP, driven through GUIs such as Lizzie or Sabaki.
- **Good at:** Historic reference; simple to read; OpenCL runs on most GPUs.
- **Weak at:** No weights in the repo; last push May 2024; KataGo has overtaken it in strength and features; CPU-only mode is slow.
- **What people say:** KataGo's own thread about a stronger 10-block net was benchmarked against Leela Zero; most people now run KataGo instead.
- **Links:** [Repo](https://github.com/leela-zero/leela-zero)
- **Discussion:** [1](https://github.com/lightvector/KataGo/issues/88)
- **Popularity:** 5,596 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49642759) · [2](https://github.com/leela-zero/leela-zero/issues/1113)

### Minigo

**neural-model** · by Google/community · configurable params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2018 · stale

- **What it does:** Open-source implementation of AlphaGo Zero on TensorFlow; the repo was archived and last pushed in March 2021.
- **Good at:** Readable reference for self-play training pipelines.
- **Weak at:** Archived; superseded by KataGo for practical play.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/tensorflow/minigo)
- **Popularity:** 3,534 GitHub stars · licence on record: Apache-2.0

### postflop-solver

**library** · by b-inary · needs about 2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2022 · stale

- **What it does:** Rust library that solves postflop poker spots with discounted CFR and multithreading, used as the backend of the WASM Postflop and Desktop Postflop GUIs.
- **Good at:** Free poker GTO solving; bunching effect for up to four folded players.
- **Weak at:** The author suspended development in October 2023 to focus on a commercial solver; breaking changes without version bumps; RAM needs are not stated and large trees are memory-hungry.
- **Research note (no link, unverified):** About 386 stars; it is the main open solver people cite.
- **Links:** [Repo](https://github.com/b-inary/postflop-solver)
- **Popularity:** 386 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://github.com/b-inary/postflop-solver/issues/46) · [2](https://github.com/b-inary/postflop-solver/issues/33) · [3](https://github.com/b-inary/postflop-solver/issues/14)

### searchless_chess (DeepMind)

**neural-model** · by Google DeepMind · 9M, 136M, 270M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Code Apache-2.0; weights CC-BY-4.0; datasets CC0 and CC-BY-4.0 · released 2024 · stale

- **What it does:** Transformer trained on Stockfish action values to choose chess moves in one forward pass with no search; research artifact accompanying a NeurIPS 2024 paper.
- **Good at:** Showing how far pure supervised distillation goes; trivially embeddable in a model-serving stack.
- **Weak at:** Research code (JAX, Python 3.10) with only a dozen commits; stronger play still needs a conventional engine.
- **Research note (no link, unverified):** Referred to in chess-LLM threads as the proof that search-free play is possible.
- **Links:** [Repo](https://github.com/google-deepmind/searchless_chess)
- **Popularity:** 670 GitHub stars · licence on record: Apache-2.0

## Where to watch

- github.com/official-stockfish/Stockfish and the Fishtest instance
- github.com/LeelaChessZero/lc0 and lczero.org network pages
- github.com/lightvector/KataGo releases and katagotraining.org
- talkchess.com and the Computer Chess Club forum
- r/chess, r/chessprogramming, r/baduk and the computer Go Discord
- OpenBench and SweHosting instances where engine authors test
- Lichess bot lists (lichess.org/player/bots)
- github.com/AndyGrant/OpenBench (engine testing)
- github.com/official-stockfish/fishtest
- Computer Othello and Gomocup communities (Egaroucid, Rapfi)
