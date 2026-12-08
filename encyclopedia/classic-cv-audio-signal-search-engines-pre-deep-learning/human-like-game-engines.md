# Human-like game engines

*Family: [Classic CV, audio signal & search engines (pre-deep-learning)](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Predict or choose the move a human of a given skill would play, or play at a chosen human strength with human-style mistakes, instead of playing perfectly.

**Uses:** Sparring partners that feel like a 1200 or 1800 player; Coaching and blunder analysis against realistic opponents; Believable game NPCs and Lichess bots; Personalised opponent models from a player's own games; Research on human decision making

## State of play

The University of Toronto CSSLab's Maia line is the centre: Maia-1 (nine Lc0 networks, one per rating band, run with 'go nodes 1'), Maia-2 (one rating-conditioned network) and Maia-3 (the Chessformer transformer family at 5M, 23M and 79M parameters, released May 2026 and now the lab's recommendation for new projects), plus Maia4All for adapting Maia-2 to an individual player from a few games. Allie (CMU) is a mixture-of-experts language-style model that predicts moves, think time and resignations from the game so far, ratings and clocks, and is MIT-licensed. Toby 2.0 (November 2026) fine-tunes Leela on over-the-board games and adds Stockfish to keep blunder rates realistic. Go has a human-style net for KataGo. Tiny chess language models (LFM2.5-230M-Chess, chess-llama, chessformer) also appear and are used as toy opponents. Licences are a recurring trap: Maia-1 weights follow the repo's GPL-3.0 with no separate model licence, Maia-3 code is AGPL-3.0, Toby is AGPL-3.0, Allie is MIT. Open problems: calibration to a stated Elo is loose (users report Maia-3 playing weaker or more repetitively than the setting), and the only practical way to host many such bots is the lichess-bot bridge.

## What's still missing

No open human-like engine for Go beyond KataGo's human SL net; no open human-like shogi, xiangqi or backgammon models found; Maia weights carry no explicit model licence. Reddit and Hacker News reaction to Maia-3 and Allie was not searched.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Allie (2.0 and 2.1)](#allie-20-and-21) | neural-model | 6.4 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [KataGo human SL net](#katago-human-sl-net) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT-style KataGo licence | active |
| [LFM2.5-230M-Chess](#lfm25-230m-chess) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, browser | Liquid AI LFM licence (lfm1.0), not an OSI licence; check terms | active |
| [lichess-bot](#lichess-bot) | tool-app | 0.1 GB | ≤16 GB | cpu | AGPL-3.0-or-later | active |
| [Maia-1 (Maia chess networks)](#maia-1-maia-chess-networks) | neural-model | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | GPL-3.0 (the maintainers said the repo licence applies to the weights too) | maintained |
| [Maia-2](#maia-2) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple | MIT | maintained |
| [Maia-3 (Chessformer)](#maia-3-chessformer) | neural-model | 0.5 GB | ≤16 GB | cpu, nvidia, apple, phone | AGPL-3.0 (code); the Hugging Face model cards carry no licence tag, so check before redistributing | active |
| [Maia4All](#maia4all) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | GPL-3.0 | active |
| [Stockfish strength limiting (UCI_LimitStrength, Skill Level)](#stockfish-strength-limiting-uci_limitstrength-skill-level) | classical-method | 0.2 GB | ≤16 GB | cpu, phone, browser | GPL-3.0 | maintained |
| [Toby 2.0](#toby-20) | tool-app | 2 GB | ≤16 GB | nvidia, cpu | AGPL-3.0 (bundled Stockfish 19 GPL-3.0, network GPL-3.0-or-later) | active |
| [chess-llama (23M) and chessformer (231M)](#chess-llama-23m-and-chessformer-231m) | neural-model | 0.2 GB | ≤16 GB | cpu, browser | No licence stated (chess-llama); MIT (chessformer) | stale |

## Entries

### Allie (2.0 and 2.1)

**neural-model** · by Yiming Zhang (CMU) · 5.6B mixture of experts (2.0); 2.1 is larger, size not stated in the card excerpt read params · needs about 6.4 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2026-11 · active

- **What it does:** Predicts the next human move plus think time and how the game ends from the game so far, both ratings, time control and clocks; play(elo=1200) samples a move as a 1200 player would. Original Allie pairs this with a time-adaptive MCTS to calibrate skill.
- **Good at:** Models human timing and resignation as well as moves; CPU int8 uses about 6.4 GB for 2.0 with a few ms per move on a big server CPU; Lichess bot package included.
- **Weak at:** Billions of parameters, far larger than Maia; custom code with trust_remote_code; the cards say research and code were produced by AI agents under the author's direction.
- **Research note (no link, unverified):** A 2B Allie 1.0 GGUF conversion has been downloaded a few hundred times; no forum thread read.
- **Links:** [Hugging Face](https://huggingface.co/yimingzhang/allie-2.1) · [Repo](https://github.com/y0mingzhang/allie) · [Paper](https://arxiv.org/abs/2410.03893)
- **Popularity:** 13 GitHub stars · 522 recent downloads · licence on record: mit

### KataGo human SL net

**neural-model** · by David Wu (lightvector) · b18c384nbt params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT-style KataGo licence · released 2024 · active

- **What it does:** Supervised network (b18c384nbt-humanv0.bin.gz, from the v1.15.0 release) that KataGo loads alongside a normal net to imitate human play at a chosen rank; the 5-kyu example config shows the setup.
- **Good at:** Human-style play and analysis in Go, including imitating a given rank or playing in a human style while staying strong.
- **Weak at:** Needs both nets and config tweaks; documented mostly through the config file and the Analysis Engine guide.
- **Research note (no link, unverified):** KaTrain exposes it as 'Human-like' and 'Simple Style' opponents; no forum thread read here.
- **Links:** [Repo](https://github.com/lightvector/KataGo)
- **Popularity:** 5,326 GitHub stars

### LFM2.5-230M-Chess

**neural-model** · by Maxime Labonne (built on Liquid AI's LFM2.5-230M) · 230M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, browser · licence: Liquid AI LFM licence (lfm1.0), not an OSI licence; check terms · released 2026 · active

- **What it does:** A 230M language model fine-tuned by Stockfish distillation to play chess: every move is a single token, the position is an 80-token prompt, the model predicts its own win probability then a move token, and the host masks logits to legal moves so it never plays illegally. ONNX and demo-Space versions exist.
- **Good at:** A tiny chess opponent that runs in a browser; legal by construction.
- **Weak at:** Not human-calibrated; it is a distilled engine, not a human-behaviour model; non-OSI licence.
- **Research note (no link, unverified):** The author's write-up and demo are the main discussion; no independent thread read.
- **Links:** [Hugging Face](https://huggingface.co/mlabonne/LFM2.5-230M-Chess)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2.5-230M-Base](https://huggingface.co/LiquidAI/LFM2.5-230M-Base)
- **Popularity:** 34 Hugging Face likes · 275 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “A 230M chess engine with a language model interface, fine-tuned from LFM2.5-230M-Base using Stockfish distillation.” [source](https://huggingface.co/mlabonne/LFM2.5-230M-Chess)

### lichess-bot

**tool-app** · by lichess-bot-devs · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0-or-later · released 2019 · active

- **What it does:** Bridge between the Lichess Bot API and UCI, XBoard or 'homemade' Python engines, with matchmaking, tournaments, opening books, tablebases and PGN saving; Docker supported.
- **Good at:** Putting Maia, Allie or any custom engine on Lichess as a public bot; the Maia maintainers added documentation for setting 'go nodes 1' in it.
- **Weak at:** Bot accounts and hosting are up to you; configuration is YAML.
- **What people say:** A pull request on the Maia repo documents how to set nodes to 1 in lichess-bot and GUIs.
- **Links:** [Repo](https://github.com/lichess-bot-devs/lichess-bot)
- **Discussion:** [1](https://github.com/CSSLab/maia-chess/pull/78)
- **Popularity:** 1,118 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “With lichess-bot, you can create and operate a bot on lichess.” [source](https://github.com/lichess-bot-devs/lichess-bot)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Your bot will be able to play against humans and bots alike, and you will be able to view these games live on lichess.” [source](https://github.com/lichess-bot-devs/lichess-bot)
- **Discussions that name it:** [1](https://github.com/lichess-bot-devs/lichess-bot/issues/222)

### Maia-1 (Maia chess networks)

**neural-model** · by University of Toronto CSSLab · small CNN, ~few M (nine Lc0 networks) params · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: GPL-3.0 (the maintainers said the repo licence applies to the weights too) · released 2020 · maintained

- **What it does:** Nine Lc0-format networks that predict the move a human around 1100 to 1900 strength would make; run them in Lc0 with 'go nodes 1' so no search is done. The lab hosts maia1, maia5 and maia9 as Lichess bots.
- **Good at:** Human-like moves at a chosen rating band; trivial hardware; works in any UCI GUI that can load Lc0.
- **Weak at:** Plays as the average player of that band, so can be stronger than the label; needs Lc0 and the 'nodes 1' setting; older than Maia-2 and Maia-3.
- **What people say:** Issues show people unsure how to set nodes to 1 in En Croissant and Scid vs PC and enthusiastic when it works; a commercial-game developer and a GPL project asked whether the weights are covered by the repo licence and were told to follow the GPL-3.0 and 'follow your upstream licences'.
- **Links:** [Repo](https://github.com/CSSLab/maia-chess) · [Paper](https://arxiv.org/abs/2006.01855) · [Home](https://maiachess.com)
- **Discussion:** [1](https://github.com/CSSLab/maia-chess/issues/75) · [2](https://github.com/CSSLab/maia-chess/issues/76)
- **Popularity:** 1,280 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47082528) · [2](https://news.ycombinator.com/item?id=47080824) · [3](https://github.com/CSSLab/maia-chess/issues/19) · [4](https://github.com/CSSLab/maia-chess/pull/57) · [5](https://github.com/CSSLab/maia-chess/issues/55) · [6](https://github.com/CSSLab/maia-chess/issues/62)

### Maia-2

**neural-model** · by University of Toronto CSSLab · unknown (small) params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2024 · maintained

- **What it does:** A single skill-aware model that predicts human moves and an expected result across Elo levels, conditioned on both players' ratings; pip install maia2; separate Rapid and Blitz checkpoints. The repo now says Maia-3 is recommended for new projects.
- **Good at:** One model for all rating bands with a Python API; runs on CUDA, Apple MPS or CPU; ChessNets ports exist on Hugging Face.
- **Weak at:** Its expected-score output is not a calibrated win probability; uses only the current position, not game history.
- **What people say:** The relevant reports are GitHub issues: users found the pretrained Rapid and Blitz nets give near-zero probability to en passant captures even when obvious, and show odd opening play such as shuffling knights back and forth when picking the top move. A fix PR notes that illegal-move masking before the softmax was done by multiplication, so illegal moves kept non-zero probability instead of being fully masked.
- **Links:** [Hugging Face](https://huggingface.co/shermansiu/maia2-rapid) · [Repo](https://github.com/CSSLab/maia2) · [Paper](https://arxiv.org/abs/2409.20553)
- **Discussion:** [1](https://github.com/CSSLab/maia2/issues/7) · [2](https://github.com/CSSLab/maia2/issues/5) · [3](https://github.com/CSSLab/maia2/pull/9)
- **Popularity:** 164 GitHub stars · 66 recent downloads · licence on record: mit

### Maia-3 (Chessformer)

**neural-model** · by University of Toronto CSSLab · 5M, 23M, 79M params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: AGPL-3.0 (code); the Hugging Face model cards carry no licence tag, so check before redistributing · released 2026-05 · active

- **What it does:** Family of chess transformers on the Chessformer architecture (square tokens, geometric attention bias) that predict human moves across skill levels and run as a UCI engine (maia3-5m, maia3-23m, maia3-79m aliases); the paper says it surpasses prior human-move prediction with under a quarter of the parameters.
- **Good at:** The current best human-move model; the 5M net is meant for first tries and CPU; community ONNX, LiteRT (phone) and web conversions already exist.
- **Weak at:** Users report it can play monotonously and not match the Elo you set; batch-1 inference has a slow Python loop in the promotion head and fp16 autocast makes it slower; seeded sampling repeats across restarts.
- **What people say:** A user running the 79M model at a 2600 setting against Stockfish reported games that were very similar to each other and did not match the stated level. Another measured an RTX 5080 at batch 1 and proposed vectorising the promotion head and using fp32 for roughly 2x speed.
- **Links:** [Hugging Face](https://huggingface.co/UofTCSSLab/Maia3-79M) · [Repo](https://github.com/CSSLab/maia3) · [Paper](https://arxiv.org/abs/2605.19091) · [Home](https://www.maiachess.com/)
- **Discussion:** [1](https://github.com/CSSLab/maia3/issues/15) · [2](https://github.com/CSSLab/maia3/issues/20) · [3](https://github.com/CSSLab/maia3/issues/17)
- **Popularity:** 233 GitHub stars · 23 Hugging Face likes · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50652384) · [2](https://github.com/CSSLab/maia3/issues/6)

### Maia4All

**neural-model** · by University of Toronto CSSLab · Maia-2 backbone plus one 128-dimensional embedding per player params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: GPL-3.0 · released 2026 · active

- **What it does:** Research code that adapts Maia-2 to an individual player from a few hundred to a hundred thousand positions by fitting a single embedding with the backbone frozen; a prototype variant initialises it from a matching network.
- **Good at:** Building an opponent that plays like a particular person from a small sample of their games.
- **Weak at:** One commit, 5 stars; the released backbone has 5 residual blocks while the paper's appendix lists 12; needs CUDA PyTorch for the documented workflows.
- **Research note (no link, unverified):** The README itself calls it a 'clean, reproducible extension rather than an exact replay' of the original run.
- **Links:** [Hugging Face](https://huggingface.co/datasets/lilvjosephtang/maia4all) · [Repo](https://github.com/CSSLab/maia4all)
- **Popularity:** 5 GitHub stars · licence on record: GPL-3.0

### Stockfish strength limiting (UCI_LimitStrength, Skill Level)

**classical-method** · by Stockfish community · needs about 0.2 GB of memory (estimate) · runs on cpu, phone, browser · licence: GPL-3.0 · released unknown · maintained

- **What it does:** Built-in options in Stockfish that weaken it to a target rating or skill level by adding controlled randomness and shallower search, the cheap alternative to a learned human-like model. Option details could not be opened this session (the wiki page failed), so listed from prior knowledge.
- **Good at:** Zero extra download; works anywhere Stockfish does.
- **Weak at:** Mistakes are random-looking rather than human-looking; a 'Better strength limiting' discussion shows contributors want it improved.
- **What people say:** The open Stockfish discussion suggests the limiter is considered weak; Maia-style models exist because of this gap.
- **Links:** [Repo](https://github.com/official-stockfish/Stockfish)
- **Discussion:** [1](https://github.com/official-stockfish/Stockfish/discussions)
- **Popularity:** 17,589 GitHub stars · licence on record: GPL-3.0

### Toby 2.0

**tool-app** · by Yosha87 · 371 MB network (toby2_b.pt) params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: AGPL-3.0 (bundled Stockfish 19 GPL-3.0, network GPL-3.0-or-later) · released 2026-11 · active

- **What it does:** UCI engine that predicts the move humans of a given rating and time control will play and each move's win/draw/loss chance, by combining a Leela-derived network fine-tuned on over-the-board games with Stockfish 19 to keep blunder rates realistic.
- **Good at:** Rating- and time-control-aware human moves and WDL; works as a UCI engine in ChessBase, Nibbler or Siby.
- **Weak at:** Accurate mode needs an NVIDIA GPU (only some cards on Linux); no official macOS package; the author notes WDL estimates are a little optimistic for the side to move at high ratings and too many draws are predicted in online rapid and blitz; very new, 12 stars.
- **Research note (no link, unverified):** No outside discussion found; the README compares itself favourably with Maia-3 on held-out classical games.
- **Links:** [Repo](https://github.com/Yosha87/Toby)
- **Popularity:** 12 GitHub stars · licence on record: AGPL-3.0

### chess-llama (23M) and chessformer (231M)

**neural-model** · by lazy-guy12; nsarrazin · 23M; 231M params · needs about 0.2 GB of memory (estimate) · runs on cpu, browser · licence: No licence stated (chess-llama); MIT (chessformer) · released 2024 · stale

- **What it does:** Small decoder-only transformers trained on Lichess games to play in UCI move text: chess-llama is a 23M Llama trained on 3M Lichess Elite games in 18 hours on one L4 GPU, runs in the browser via transformers.js and beats Stockfish at its lowest skill level; chessformer is a 231M GPT-2 trained on checkmate games.
- **Good at:** Cheap human-flavoured opponents and good teaching examples of small-LLM game training.
- **Weak at:** Plays at beginner-to-club level and can be erratic; no maintenance after 2025.
- **Research note (no link, unverified):** The chess-llama author's blog post and browser demo drove its likes (24).
- **Links:** [Hugging Face](https://huggingface.co/lazy-guy12/chess-llama)
- **Popularity:** 24 Hugging Face likes · 586 recent downloads

## Where to watch

- github.com/CSSLab (maia-chess, maia2, maia3, maia4all)
- huggingface.co/UofTCSSLab and yimingzhang/allie-*
- maiachess.com and the Maia Discord
- lichess.org/team/maia-bots
- arXiv search for human-aligned chess and human move prediction
- r/chess and r/chessprogramming
