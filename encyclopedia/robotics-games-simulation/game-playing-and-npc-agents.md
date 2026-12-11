# Game-playing and NPC agents

*Family: [Robotics, games & simulation](README.md) · 24 entries · maturity: mature · researched 2026-12-10*

Software that plays games or drives non-player characters, from search-based engines to reinforcement-learning policies and models trained on gameplay video.

**Uses:** Chess and Go analysis and practice partners at chosen strengths; Automated game testing and balance checking; Training RL agents inside Godot or Unity games; Human-like or handicapped opponents; Research on generalist game-playing agents

## State of play

Search-plus-network engines for board games are the oldest and most reliable corner: Stockfish, Lc0 and KataGo run on a laptop and are far past human strength; a Hacker News thread in 2026 reports a top Go professional beating KataGo only with a two-stone handicap. Human-like play is its own niche (Maia, Maia-2). Reinforcement-learning tooling is mature and mostly permissive: Stable-Baselines3, CleanRL, PufferLib, Gymnasium, OpenSpiel, Pgx, Godot RL Agents and Unity ML-Agents. The newest direction is generalist agents learned from gameplay video, led by NVIDIA's NitroGen (gamepad actions from raw frames, non-commercial) and the Minecraft line (VPT, STEVE-1, MineStudio). Tiny language models that play chess (LFM2.5-230M-Chess) are mostly curiosities beside real engines. Open problems are long-horizon planning in 3D games and agents that work in a game you did not train on.

## What's still missing

No open generalist agent runs a game you did not train it on with mouse and keyboard; NitroGen is non-commercial and gamepad-only. Open 3D-game agents that fit in 16 GB and are commercially usable are missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Behavior trees, utility AI and GOAP](#behavior-trees-utility-ai-and-goap) | classical-method | 0.1 GB | ≤16 GB | cpu, mcu, phone, browser | MIT (BehaviorTree.CPP and Beehave) | active |
| [ChessFly (FlyWire connectome chess player)](#chessfly-flywire-connectome-chess-player) | neural-model | 0.1 GB | ≤16 GB | cpu | other (FlyWire non-commercial terms apply to derived material) | active |
| [DreamerV3](#dreamerv3) | neural-model | 2 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [GameScaling and GameDojo (THUSI-Lab)](#gamescaling-and-gamedojo-thusi-lab) | neural-model | 3 GB | ≤16 GB | nvidia, apple | Apache-2.0 (GameScaling checkpoints) | active |
| [Godot RL Agents](#godot-rl-agents) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | maintained |
| [KataGo](#katago) | neural-model | 1 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT-style custom licence (bundled libraries have their own terms) | active |
| [Lc0 (Leela Chess Zero)](#lc0-leela-chess-zero) | neural-model | 1 GB | ≤16 GB | nvidia, amd, apple, cpu | GPL-3.0 | active |
| [LFM2.5-230M-Chess](#lfm25-230m-chess) | neural-model | 0.5 GB | ≤16 GB | cpu, phone, apple, nvidia | LFM1.0 licence (custom Liquid AI licence; read the terms) | active |
| [Lumine 2](#lumine-2) | neural-model | 14.1 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [Maia and Maia-2](#maia-and-maia-2) | neural-model | 0.2 GB | ≤16 GB | cpu, nvidia | GPL-3.0 (Maia-1 weights and code); MIT (Maia-2) | maintained |
| [Metamon](#metamon) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | MIT | active |
| [NetHack Learning Environment (NLE)](#nethack-learning-environment-nle) | library | 1 GB | ≤16 GB | cpu | NetHack General Public License | maintained |
| [NitroGen](#nitrogen) | neural-model | 2 GB | ≤16 GB | nvidia | NVIDIA one-way non-commercial licence (trap); SigLIP2 backbone is Apache-2.0 | active |
| [OpenSpiel and Pgx](#openspiel-and-pgx) | library | 1 GB | ≤16 GB | cpu, nvidia | Apache-2.0 (both) | active |
| [PufferLib](#pufferlib) | library | 2 GB | ≤16 GB | cpu, nvidia | MIT | active |
| [searchless_chess (270M transformer)](#searchless_chess-270m-transformer) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | Apache-2.0 code; check the data and checkpoint terms | maintained |
| [Stable-Baselines3 and CleanRL](#stable-baselines3-and-cleanrl) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Stockfish](#stockfish) | classical-method | 0.1 GB | ≤16 GB | cpu, phone, browser, apple | GPL-3.0 | active |
| [Unity ML-Agents](#unity-ml-agents) | library | 2 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | maintained |
| [VPT and MineStudio (STEVE-1)](#vpt-and-minestudio-steve-1) | neural-model | 3 GB | ≤16 GB | nvidia | MIT | maintained |
| [chessformer (232M GPT-2)](#chessformer-232m-gpt-2) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, browser | MIT | stale |
| [ChessGPT (Waterhorse)](#chessgpt-waterhorse) | neural-model | 3 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | stale |
| [JAT (Jack of All Trades)](#jat-jack-of-all-trades) | neural-model | 1 GB | ≤16 GB | nvidia, cpu | not stated on the Hub card | stale |
| [PokemonRedExperiments](#pokemonredexperiments) | neural-model | 2 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### Behavior trees, utility AI and GOAP

**classical-method** · by community (BehaviorTree.CPP, Beehave and others) · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: MIT (BehaviorTree.CPP and Beehave) · released 2015 · active

- **What it does:** The non-learned NPC decision stack used in most shipped games: behaviour trees, utility scoring and goal-oriented action planning, with libraries for C++/ROS and for Godot.
- **Good at:** Predictable, debuggable NPC behaviour with no training data and near-zero cost.
- **Weak at:** Hand-authored; adapting to new situations needs a designer.
- **What people say:** The Hacker News MarioGPT thread repeats the common developer view that classic heuristics already solve most NPC and level-design jobs without any neural model.
- **Links:** [Repo](https://github.com/BehaviorTree/BehaviorTree.CPP)
- **Discussion:** [1](https://news.ycombinator.com/item?id=34802287)
- **Popularity:** 4,325 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38927639) · [2](https://github.com/BehaviorTree/BehaviorTree.CPP/issues/563) · [3](https://github.com/BehaviorTree/BehaviorTree.CPP/issues/106)

### ChessFly (FlyWire connectome chess player)

**neural-model** · by mlabonne (Maxime Labonne) · n/a (about 0.1 GB of weights) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: other (FlyWire non-commercial terms apply to derived material) · released 2026-09 · active

- **What it does:** A chess move and value network whose wiring is the complete FlyWire connectome of an adult fruit fly. The connectome is kept fixed and only per-connection gains, neuron gains and thresholds are learned, and legal moves are chosen from the policy output.
- **Good at:** Small, fully specified research model for studying how a fixed biological wiring diagram can be trained for a board game.
- **Weak at:** A research artefact rather than a playing engine; the repository does not redistribute the connectome, which must be rebuilt from the FlyWire release.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/mlabonne/chessfly) · [Home](https://hf.co/spaces/mlabonne/chessfly)

### DreamerV3

**neural-model** · by Danijar Hafner (Google DeepMind) · 12M-400M params · needs about 2 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2023-01 · maintained

- **What it does:** Model-based RL: learns a latent world model from experience and trains an actor-critic inside imagined rollouts; one set of hyperparameters across Atari, DMLab, Minecraft and control tasks.
- **Good at:** Sample-efficient learning in games and control tasks without per-task tuning.
- **Weak at:** JAX stack and long training runs for big settings.
- **What people say:** The Crafter example is reported to run out of the box on the first try. A recurring limitation is that DreamerV3 explores by stochastic actions rather than intrinsic novelty rewards, so sparse-reward tasks that need many repeated actions are hard for it. It is reported to reach diamonds in its Minecraft demo videos.
- **Links:** [Repo](https://github.com/danijar/dreamerv3)
- **Discussion:** [1](https://github.com/danijar/dreamerv3/issues/17) · [2](https://news.ycombinator.com/item?id=43613216) · [3](https://news.ycombinator.com/item?id=43616978)
- **Popularity:** 4,046 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/danijar/dreamerv3/issues/43)

### GameScaling and GameDojo (THUSI-Lab)

**neural-model** · by THUSI-Lab (Tsinghua) · 0.8B, 2B, 4B (GameDojo), 9B; 27B sibling does not fit params · needs about 3 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 (GameScaling checkpoints) · released 2026-10 · active

- **What it does:** Qwen3.5-based vision-language game agents that read screenshots and emit keyboard-and-mouse actions across many games; GameDojo-4B has community GGUF quantizations for llama.cpp.
- **Good at:** The closest open thing to a small generalist screen-reading game agent; sizes from 0.8B up to 9B.
- **Weak at:** Very new; community reports on unseen games not found. The 27B variant is out of scope.
- **Research note (no link, unverified):** Hub activity is small but active: the 2B and 9B S3 checkpoints have about 3K downloads each and bartowski's GameDojo-4B GGUF about 4.4K (Hub stats, not a thread).
- **Links:** [Hugging Face](https://huggingface.co/THUSI-Lab/GameScaling-2B-S3) · [Paper](https://arxiv.org/abs/2610.28698)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5-2B (general VLM for document QA)](../documents-text/document-question-answering-legacy.md#qwen35-2b-general-vlm-for-document-qa)
- **Popularity:** 10 Hugging Face likes · 2,746 recent downloads · licence on record: apache-2.0

### Godot RL Agents

**library** · by Edward Beeching (Hugging Face) and community · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2021-12 · maintained

- **What it does:** A bridge that lets Godot games act as Gymnasium-style RL environments and trains PPO or other policies with Stable-Baselines3, CleanRL or Ray; trained policies export to ONNX and run inside Godot.
- **Good at:** Small NPC policies that run in the game itself with no server.
- **Weak at:** Limited to Godot; documentation is lighter than for Unity ML-Agents.
- **What people say:** In a Hacker News thread about why AI isn't producing profitable indie games, the main complaint is audience attitude to AI use, not the tools.
- **Links:** [Repo](https://github.com/edbeeching/godot_rl_agents)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46548947)
- **Popularity:** 1,646 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=33794633) · [2](https://github.com/edbeeching/godot_rl_agents/pull/140) · [3](https://github.com/edbeeching/godot_rl_agents/issues/107) · [4](https://github.com/edbeeching/godot_rl_agents/issues/40) · [5](https://github.com/edbeeching/godot_rl_agents/pull/25) · [6](https://github.com/edbeeching/godot_rl_agents/issues/66)

### KataGo

**neural-model** · by David J. Wu (lightvector) · networks from 6 to 60 blocks params · needs about 1 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT-style custom licence (bundled libraries have their own terms) · released 2019-02 · active

- **What it does:** A strong open-source Go engine trained AlphaZero-style with many enhancements, with territory estimates, handicap play and analysis APIs; backends for CUDA, OpenCL, TensorRT, Metal and CPU Eigen.
- **Good at:** Go analysis and teaching tools on any GPU; the README says it remained one of the strongest open Go bots as of 2026.
- **Weak at:** Large networks want a decent GPU; known adversarial-pattern weaknesses are a research topic.
- **What people say:** A 2026 Hacker News thread debates a headline that a top professional beat KataGo with a two-stone advantage; readers note the handicap direction and that a two-stone edge against KataGo is extraordinary.
- **Links:** [Repo](https://github.com/lightvector/KataGo)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49544762)
- **Popularity:** 5,326 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “KataGo was trained using an AlphaZero-like process with many enhancements and improvements, and is capable of reaching top levels rapidly and entirely from scratch with no outside data, improving only via self-play.” “KataGo has a fully working implementation of Monte-Carlo Graph Search, extending MCTS to operate on graphs instead of just trees!” [source](https://github.com/lightvector/KataGo)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50603665) · [2](https://github.com/lightvector/KataGo/issues/321)

### Lc0 (Leela Chess Zero)

**neural-model** · by Lc0 community · networks from a few MB to hundreds of MB params · needs about 1 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: GPL-3.0 · released 2018 · active

- **What it does:** An AlphaZero-style engine: a neural network evaluates positions and Monte-Carlo tree search picks moves. Backends cover CUDA, ROCm, Metal, OpenCL and CPU BLAS.
- **Good at:** Positional, human-style strategic play and a huge library of networks including small ones for CPUs.
- **Weak at:** Needs a GPU for top strength; tactics at low node counts are less sharp than Stockfish.
- **What people say:** A Hacker News thread in January 2026 credits Claude Code with porting the CUDA backend to ROCm in a short time, and another thread highlights master-level play without a queen. Maia networks plug into Lc0.
- **Links:** [Repo](https://github.com/LeelaChessZero/lc0) · [Home](https://lczero.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46774637) · [2](https://news.ycombinator.com/item?id=43359318)
- **Popularity:** 3,305 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/LeelaChessZero/lc0/pull/87) · [2](https://github.com/LeelaChessZero/lc0/pull/700)

### LFM2.5-230M-Chess

**neural-model** · by Maxime Labonne (Liquid LFM2.5 base) · 0.23B params · needs about 0.5 GB of memory (estimate) · runs on cpu, phone, apple, nvidia · licence: LFM1.0 licence (custom Liquid AI licence; read the terms) · released 2026-09 · active

- **What it does:** A 230M-parameter language model fine-tuned to play chess directly as text, with GGUF and ONNX builds that run in a browser or on a phone.
- **Good at:** Showing small LLMs can play club-level chess in a few hundred MB.
- **Weak at:** Not a replacement for a real engine; custom licence limits some commercial use.
- **Research note (no link, unverified):** Gathered a few dozen likes on the Hub; the author's write-up promotes it as a 2000-Elo-class tiny model.
- **Links:** [Hugging Face](https://huggingface.co/mlabonne/LFM2.5-230M-Chess)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/LFM2.5-230M-Base](https://huggingface.co/LiquidAI/LFM2.5-230M-Base)
- **Popularity:** 34 Hugging Face likes · 275 recent downloads · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “A 230M chess engine with a language model interface, fine-tuned from LFM2.5-230M-Base using Stockfish distillation.” [source](https://huggingface.co/mlabonne/LFM2.5-230M-Chess)

### Lumine 2

**neural-model** · by LumineResearch · 9.65B params · needs about 14.1 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-12 · active

- **What it does:** Open generalist game agent that watches the screen at 5 Hz, plays with keyboard and mouse at 30 Hz, and optionally reasons before acting, completing full-length AAA game storylines.
- **Good at:** Playing unseen modern AAA games in real time using only screenshots and keyboard/mouse actions, with long-term episode memory over tens of hours.
- **Weak at:** Thinks mostly in Chinese even for English-UI games in the default model; the English variant is less thoroughly evaluated; needs a capable GPU alongside the game.
- **What people say:** The only relevant comment is a brief mention from a commenter who called Lumine their favorite recent release from ByteDance, in a remark about how aggressively the company publishes research. It offers no details on hands-on use, performance, or comparisons.
- **Links:** [Hugging Face](https://huggingface.co/LumineResearch/Lumine2)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46183087)
- **Popularity:** 240 Hugging Face likes · 1,208 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Lumine 2 is an open generalist game agent that watches the screen, plays with a keyboard and mouse, and thinks when it needs to, like a human player.” [source](https://huggingface.co/LumineResearch/Lumine2)

### Maia and Maia-2

**neural-model** · by University of Toronto CSSLab · ~0.02B (Maia-2 Rapid) params · needs about 0.2 GB of memory (estimate) · runs on cpu, nvidia · licence: GPL-3.0 (Maia-1 weights and code); MIT (Maia-2) · released 2020-11 · maintained

- **What it does:** Chess networks trained on Lichess games to predict the move a human at a chosen rating would play, rather than the best move. Maia-2 conditions on both players' ratings with one model.
- **Good at:** Believable opponents at 1100-1900 levels, predicting human mistakes and building personalised training.
- **Weak at:** Not strong at the top end; Maia-1 filters out bullet and time-pressure moves so it does not model hurried play.
- **What people say:** In the original Hacker News thread, readers highlighted the personalised-blunder training use case and asked about time controls; the authors replied they dropped bullet and low-clock moves on purpose.
- **Links:** [Hugging Face](https://huggingface.co/shermansiu/maia2-rapid) · [Repo](https://github.com/CSSLab/maia-chess) · [Home](https://www.maiachess.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=25810034) · [2](https://news.ycombinator.com/item?id=44726092)
- **Popularity:** 1,280 GitHub stars · 66 recent downloads · licence on record: mit

### Metamon

**neural-model** · by UT Austin RPL · 15M-200M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2025-04 · active

- **What it does:** Reinforcement-learning and imitation agents for competitive Pokemon battles on Pokemon Showdown, with datasets of 5M+ human battles, 20M+ self-play trajectories and 40+ released checkpoints.
- **Good at:** Competitive singles play in generations 1-4 and new rulesets; checkpoints from a 15M beginner net up to 200M.
- **Weak at:** Needs a local Showdown server and the AMAGO RL codebase; Showdown changes break things.
- **What people say:** Used for reinforcement learning and imitation on competitive Pokemon battles, described as a fun, educational way to try reward-free models on a partially observable problem. Recent updates added Gen 9 OU datasets and an option to mask illegal actions, since invalid choices previously led to a random valid move being selected.
- **Links:** [Hugging Face](https://huggingface.co/jakegrigsby/metamon) · [Repo](https://github.com/UT-Austin-RPL/metamon) · [Paper](https://arxiv.org/abs/2504.04395)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48532466) · [2](https://github.com/UT-Austin-RPL/metamon/pull/26)
- **Popularity:** 151 GitHub stars · 6 Hugging Face likes · licence on record: apache-2.0

### NetHack Learning Environment (NLE)

**library** · by Meta AI · needs about 1 GB of memory (estimate) · runs on cpu · licence: NetHack General Public License · released 2020 · maintained

- **What it does:** A Gymnasium environment around NetHack for long-horizon, procedurally generated RL research.
- **Good at:** A hard benchmark where scripted bots still beat most learned agents.
- **Weak at:** Research-only; no strong open learned agent.
- **What people say:** One commenter suggests the machine-learning community has mostly quietly given up on the NetHack Learning Environment challenge. Another says its appeal lies largely in the large human play dataset, including expert demonstrations.
- **Links:** [Repo](https://github.com/facebookresearch/nle)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44111501) · [2](https://news.ycombinator.com/item?id=33574756)
- **Popularity:** 984 GitHub stars

### NitroGen

**neural-model** · by NVIDIA (MineDojo / NVIDIA GEAR) · 0.5B (0.49B) params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: NVIDIA one-way non-commercial licence (trap); SigLIP2 backbone is Apache-2.0 · released 2025-12 · active

- **What it does:** A diffusion-transformer agent trained by behaviour cloning on 40,000 hours of gameplay across more than 1,000 games; it maps 256x256 RGB frames to gamepad actions. The repo drives Windows games and the model can be served from Linux.
- **Good at:** Gamepad-friendly genres such as action, platformer and racing; one model across many games.
- **Weak at:** Worse on mouse-and-keyboard games like RTS and MOBA; you supply your own game copies.
- **What people say:** A Hacker News commenter under the Waypoint-1 thread points to NitroGen as the 'opposite and complementary' project to world models: one plays games while the other generates them. The Hub repo drew several hundred likes.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/NitroGen) · [Repo](https://github.com/MineDojo/NitroGen) · [Paper](https://arxiv.org/abs/2601.02427)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46733301)
- **Popularity:** 2,263 GitHub stars · 581 Hugging Face likes · licence on record: other
- **How it works, from the project's page** (picked by a model, not rewritten): “NitroGen is a unified vision-to-action foundation model designed to play video games directly from raw frames.” [source](https://huggingface.co/nvidia/NitroGen)
- **When to use it, from the project's page** (picked by a model, not rewritten): “NitroGen works best on games designed for gamepad controls (e.g., action, platformer, and racing games) and is less effective on games that rely heavily on mouse and keyboard (e.g., RTS, MOBA).” [source](https://huggingface.co/nvidia/NitroGen)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “NitroGen works best on games designed for gamepad controls (e.g., action, platformer, and racing games) and is less effective on games that rely heavily on mouse and keyboard (e.g., RTS, MOBA).” [source](https://huggingface.co/nvidia/NitroGen)
- **Discussions that name it:** [1](https://github.com/MineDojo/NitroGen/issues/7) · [2](https://github.com/MineDojo/NitroGen/issues/19) · [3](https://github.com/MineDojo/NitroGen/issues/6) · [4](https://github.com/MineDojo/NitroGen/issues/24)

### OpenSpiel and Pgx

**library** · by Google DeepMind; Sotetsu Koyamada and contributors · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 (both) · released 2019 · active

- **What it does:** Game libraries with search and learning algorithms: OpenSpiel provides 70+ games and MCTS, CFR and RL; Pgx runs vectorised board-game simulators on GPUs in JAX.
- **Good at:** Imperfect-information games such as poker via CFR solvers, and fast self-play loops.
- **Weak at:** Research-oriented APIs.
- **Research note (no link, unverified):** These are standard dependencies in game-AI papers.
- **Links:** [Repo](https://github.com/google-deepmind/open_spiel)
- **Popularity:** 5,635 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-deepmind/open_spiel/pull/376) · [2](https://github.com/google-deepmind/open_spiel/pull/746) · [3](https://github.com/google-deepmind/open_spiel/pull/689) · [4](https://github.com/google-deepmind/open_spiel/pull/969) · [5](https://github.com/google-deepmind/open_spiel/pull/894)

### PufferLib

**library** · by PufferAI · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2022 · active

- **What it does:** A fast reinforcement-learning library with its own training algorithm, vectorised C environments and tuning, described by its authors as able to train tiny superhuman models in seconds.
- **Good at:** Throughput; games and environments from Ocean simulate at millions of steps per second.
- **Weak at:** Smaller docs and community than Stable-Baselines3.
- **What people say:** Hacker News shows a 4.0 release post; the project asks for support on Discord before filing issues.
- **Links:** [Repo](https://github.com/PufferAI/PufferLib) · [Home](https://puffer.ai)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47672664)
- **Popularity:** 7,035 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/PufferAI/PufferLib/issues/409) · [2](https://news.ycombinator.com/item?id=43276578) · [3](https://news.ycombinator.com/item?id=46449163)

### searchless_chess (270M transformer)

**neural-model** · by Google DeepMind · 9M-270M params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 code; check the data and checkpoint terms · released 2024-02 · maintained

- **What it does:** Transformers trained on 10 million games annotated by Stockfish 16 to output move values directly, playing strong chess without any search at inference.
- **Good at:** Showing that a single forward pass can play high-level chess; ships the ChessBench dataset and Lc0 hooks.
- **Weak at:** Weaker than search engines in practice; JAX stack to set up.
- **What people say:** Known for playing strong chess with no search at inference, using only a neural network. Some discussion notes it can still draw or lose in some positions. People loading the released checkpoints have hit problems: a notebook import error, a shape mismatch loading the 270M checkpoint, no config for the 9M state-value model, and a UnicodeDecodeError when reading the .bag dataset files.
- **Links:** [Repo](https://github.com/google-deepmind/searchless_chess)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42149451) · [2](https://news.ycombinator.com/item?id=39318248) · [3](https://github.com/google-deepmind/searchless_chess/issues/9) · [4](https://github.com/google-deepmind/searchless_chess/issues/6) · [5](https://github.com/google-deepmind/searchless_chess/issues/5) · [6](https://github.com/google-deepmind/searchless_chess/issues/7)
- **Popularity:** 670 GitHub stars · licence on record: Apache-2.0

### Stable-Baselines3 and CleanRL

**library** · by DLR-RM; CleanRL developers · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2019 · active

- **What it does:** Reference reinforcement-learning algorithm implementations (PPO, SAC, DQN and more): SB3 as a polished library, CleanRL as single-file readable scripts.
- **Good at:** Reproducible baselines and the standard back-end for game-engine RL bridges.
- **Weak at:** Not the fastest; Gymnasium version drift.
- **Research note (no link, unverified):** Godot RL Agents and many tutorials use them as the training back-end.
- **Links:** [Repo](https://github.com/DLR-RM/stable-baselines3)
- **Popularity:** 14,098 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Stable Baselines3 (SB3) is a set of reliable implementations of reinforcement learning algorithms in PyTorch.” [source](https://github.com/DLR-RM/stable-baselines3)
- **Discussions that name it:** [1](https://github.com/DLR-RM/stable-baselines3/pull/780) · [2](https://github.com/DLR-RM/stable-baselines3/pull/243) · [3](https://github.com/DLR-RM/stable-baselines3/pull/13) · [4](https://github.com/DLR-RM/stable-baselines3/pull/30) · [5](https://github.com/DLR-RM/stable-baselines3/pull/704)

### Stockfish

**classical-method** · by Stockfish developers · NNUE nets of tens of MB params · needs about 0.1 GB of memory (estimate) · runs on cpu, phone, browser, apple · licence: GPL-3.0 · released 2008 · active

- **What it does:** Alpha-beta chess search with an efficiently updatable neural network (NNUE) evaluation, running on CPU only.
- **Good at:** Top chess strength on a phone or laptop with almost no memory; the default analysis engine behind Lichess and most apps.
- **Weak at:** Plays inhuman moves, which is unhelpful for human-like practice; GPL-3.0 obligations apply to products that embed it.
- **What people say:** Hacker News chess threads treat it as the baseline everything else is measured against; the Lc0 author community notes Stockfish training data uses Lc0 data under ODbL.
- **Links:** [Repo](https://github.com/official-stockfish/Stockfish)
- **Discussion:** [1](https://news.ycombinator.com/item?id=25978337)
- **Popularity:** 17,589 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=9060372) · [2](https://news.ycombinator.com/item?id=8811446) · [3](https://github.com/official-stockfish/Stockfish/issues/2728)

### Unity ML-Agents

**library** · by Unity Technologies · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2017 · maintained

- **What it does:** A Unity package plus a PyTorch trainer (PPO, SAC, self-play and imitation) for training agents in Unity scenes and exporting ONNX brains.
- **Good at:** The mainstream choice for game-dev RL with tutorials and curricula.
- **Weak at:** Tied to Unity versions; slow environment stepping compared with vectorised JAX or C simulators.
- **What people say:** Lots of older tutorials and threads on Hacker News; the tooling is widely taught but rarely shipped in final games.
- **Links:** [Repo](https://github.com/Unity-Technologies/ml-agents)
- **Discussion:** [1](https://news.ycombinator.com/item?id=28965503)
- **Popularity:** 19,925 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46774273) · [2](https://news.ycombinator.com/item?id=43467571)

### VPT and MineStudio (STEVE-1)

**neural-model** · by OpenAI (VPT); CraftJarvis (MineStudio) · up to ~0.5B params · needs about 3 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2022-06 · maintained

- **What it does:** Minecraft agents trained on video: VPT learns from unlabeled gameplay with an inverse-dynamics model; MineStudio packages STEVE-1 and other policies with a simulator and training pipeline.
- **Good at:** The main open Minecraft agent stack; behaviour cloning checkpoints you can run locally.
- **Weak at:** VPT code pins old PyTorch; Minecraft simulation setup is fiddly.
- **What people say:** Praised as an important open research dataset for training Minecraft agents and world models. Running the released VPT agent on Windows has produced launch errors, and some dataset chunks return 404s. A reported bug in the camera action post-processing rounds fractional camera values to integers (5.625 becomes 5), which affects anyone reusing the dataloader.
- **Links:** [Hugging Face](https://huggingface.co/CraftJarvis/MineStudio_STEVE-1.official) · [Repo](https://github.com/openai/Video-Pre-Training)
- **Discussion:** [1](https://github.com/openai/Video-Pre-Training/issues/16) · [2](https://github.com/openai/Video-Pre-Training/issues/21) · [3](https://github.com/openai/Video-Pre-Training/issues/13) · [4](https://github.com/openai/Video-Pre-Training/issues/54)
- **Popularity:** 1,763 GitHub stars · 1 Hugging Face likes · 2,467 recent downloads · licence on record: MIT

### chessformer (232M GPT-2)

**neural-model** · by nsarrazin · 0.23B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, browser · licence: MIT · released 2024-11 · stale

- **What it does:** A GPT-2-size transformer trained on Lichess games that plays chess from move text, with an ONNX export for in-browser play.
- **Good at:** Plays legal, human-like moves with no search; runs in a browser.
- **Weak at:** Plays well below a real engine.
- **Research note (no link, unverified):** About 12K downloads; shown in a Hub chess-arena space (Hub stats).
- **Links:** [Hugging Face](https://huggingface.co/nsarrazin/chessformer)
- **Popularity:** 10 Hugging Face likes · 555 recent downloads · licence on record: mit

### ChessGPT (Waterhorse)

**neural-model** · by Waterhorse · 3B base and chat (RedPajama-based) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2023-06 · stale

- **What it does:** A language model fine-tuned on chess text and game data to chat about chess and suggest moves.
- **Good at:** Natural-language explanation of chess ideas.
- **Weak at:** Not a strong player; dated base model.
- **Research note (no link, unverified):** Still a few hundred downloads per month on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/Waterhorse/chessgpt-chat-v1)
- **Popularity:** 12 Hugging Face likes · 342 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Additionally, given that its training is rooted in online data, the model may inadvertently reflect and perpetuate common online stereotypes and biases.” [source](https://huggingface.co/Waterhorse/chessgpt-chat-v1)

### JAT (Jack of All Trades)

**neural-model** · by Hugging Face / community · 0.19B params · needs about 1 GB of memory (estimate) · runs on nvidia, cpu · licence: not stated on the Hub card · released 2024-01 · stale

- **What it does:** A multi-task transformer agent trained on Atari, BabyAI, Meta-World and MuJoCo tasks with one set of weights.
- **Good at:** A reference for single-model multi-environment RL.
- **Weak at:** Not updated since 2024; superseded by newer approaches.
- **Research note (no link, unverified):** About 9.8K downloads and 99 likes on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/jat-project/jat) · [Paper](https://arxiv.org/abs/2402.09844)
- **Popularity:** 99 Hugging Face likes · 217 recent downloads

### PokemonRedExperiments

**neural-model** · by Peter Whidden (community) · small PPO policy params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2023-10 · stale

- **What it does:** PPO reinforcement learning that plays Pokemon Red in an emulator using screen pixels and exploration rewards.
- **Good at:** An approachable showcase of RL on a real game with no custom environment API.
- **Weak at:** Hand-crafted rewards and a single game.
- **What people say:** Popularised by a YouTube video that was reshared on Hacker News in 2023-2025 (the threads read had few comments).
- **Links:** [Repo](https://github.com/PWhiddy/PokemonRedExperiments)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37860747)
- **Popularity:** 7,945 GitHub stars · licence on record: MIT

## Where to watch

- Lichess and Lc0 community blogs
- r/chess and r/baduk for engine news
- MineDojo and CraftJarvis (Minecraft agents)
- NVIDIA GEAR lab (NitroGen follow-ups)
- edbeeching/godot_rl_agents
- r/reinforcementlearning and r/gamedev
- PufferAI Discord
