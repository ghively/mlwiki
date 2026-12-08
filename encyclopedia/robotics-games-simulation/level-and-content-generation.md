# Level and content generation

*Family: [Robotics, games & simulation](README.md) · 7 entries · maturity: mature · researched 2026-12-02*

Creates game levels, maps, sprites or other content procedurally, either with classical algorithms or small generative models.

**Uses:** Endless platformer or dungeon levels; Tile maps and city layouts; Terrain and noise-based worlds; Pixel-art sprites and game assets

## State of play

For shipping games the proven tools are still classical: wave function collapse, Markov-rule systems such as MarkovJunior, noise libraries and BSP or cellular-automata dungeons. Hacker News threads show a recurring view that simple heuristics (Spelunky is the usual example) beat neural generators for 2D levels because they run inside the game and need no model. Neural options exist but are small and research-flavoured: MarioGPT (a fine-tuned distilgpt2 that writes Mario levels from text prompts), reinforcement-learning generators from the PCGRL project, and small seq2seq models for puzzle levels. Image LoRAs on FLUX produce sprite sheets and game-asset art but belong with image generation. Real-time generative worlds (see the world-models category) are the newer cousin of this field. Open problems are playability guarantees and style control from neural generators.

## What's still missing

No open model generates playable levels for arbitrary games with guaranteed solvability; neural level generators are mostly Mario-specific research prototypes. Small text-to-tilemap models are missing.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [FastNoiseLite and FastNoise2](#fastnoiselite-and-fastnoise2) | library | 0.1 GB | ≤16 GB | cpu, mcu, phone, browser | MIT | active |
| [FLUX sprite and game-asset LoRAs](#flux-sprite-and-game-asset-loras) | neural-model | 10 GB | ≤16 GB | nvidia, apple | Apache-2.0 on these LoRAs; the FLUX base model licences still apply | active |
| [MarkovJunior](#markovjunior) | classical-method | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [WaveFunctionCollapse (WFC)](#wavefunctioncollapse-wfc) | classical-method | 0.1 GB | ≤16 GB | cpu, browser, phone | MIT | active |
| [Flan-T5 level-generation fine-tunes](#flan-t5-level-generation-fine-tunes) | neural-model | 1 GB | ≤16 GB | cpu, nvidia | not stated on the card | stale |
| [MarioGPT](#mariogpt) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT | stale |
| [PCGRL (gym-pcgrl)](#pcgrl-gym-pcgrl) | library | 1 GB | ≤16 GB | cpu, nvidia | MIT | stale |

## Entries

### FastNoiseLite and FastNoise2

**library** · by Auburn (Jordan Peck) · needs about 0.1 GB of memory (estimate) · runs on cpu, mcu, phone, browser · licence: MIT · released 2020 · active

- **What it does:** Fast noise-generation libraries (Perlin, simplex, cellular, domain warp) with ports for C#, Godot, JavaScript and many languages; the backbone of terrain and cave generation.
- **Good at:** Real-time terrain and texture noise at near-zero cost.
- **Weak at:** Noise alone does not give structure; combine with WFC or rules.
- **Research note (no link, unverified):** No forum thread read this session; it is widely bundled in engines and mods.
- **Links:** [Repo](https://github.com/Auburn/FastNoiseLite)
- **Popularity:** 3,576 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Auburn/FastNoiseLite/issues/54) · [2](https://github.com/Auburn/FastNoiseLite/pull/64) · [3](https://github.com/Auburn/FastNoiseLite/issues/26)

### FLUX sprite and game-asset LoRAs

**neural-model** · by community (svntax-dev, gokaygokay and others) · LoRA adapters on FLUX.2 klein and FLUX.1 dev params · needs about 10 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 on these LoRAs; the FLUX base model licences still apply · released 2024-11 · active

- **What it does:** Image LoRAs that generate pixel-art walk-cycle sprite sheets or 2D game assets in a fixed style.
- **Good at:** Sprite sheets with consistent frames from a text prompt.
- **Weak at:** Needs a 12B-class base model (8-10 GB quantized), manual cleanup and base-licence checks.
- **Research note (no link, unverified):** The 4-direction walk sprite LoRA has dozens of likes on the Hub; no forum thread read.
- **Links:** [Hugging Face](https://huggingface.co/svntax-dev/pixel_spritesheet_4walk_small_lora_v1)
- **Family** (as declared on Hugging Face): adapter on [black-forest-labs/FLUX.2-klein-base-4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B)
- **Popularity:** 48 Hugging Face likes · 2,393 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “A pixel art spritesheet LoRA for small 32x32 characters, with animation frames for walking up&#x2F;down&#x2F;left&#x2F;right, standing with both arms raised, jumping left&#x2F;right, and lying on the floor.” [source](https://huggingface.co/svntax-dev/pixel_spritesheet_4walk_small_lora_v1)

### MarkovJunior

**classical-method** · by Maxim Gumin · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022-06 · maintained

- **What it does:** A probabilistic programming language of ordered rewrite rules with constraint-propagation inference, used for mazes, caves, buildings and 3D tile models.
- **Good at:** Expressing procedural generators in a few XML lines and adding inference between a start and goal state.
- **Weak at:** A niche DSL with an unusual mental model.
- **What people say:** Show HN commenters called the README 'in a class of its own' and said they had been toying with similar ideas.
- **Links:** [Repo](https://github.com/mxgmn/MarkovJunior)
- **Discussion:** [1](https://news.ycombinator.com/item?id=31581158)
- **Popularity:** 8,642 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “MarkovJunior is a probabilistic programming language where programs are combinations of rewrite rules and inference is performed via constraint propagation.” [source](https://github.com/mxgmn/MarkovJunior)
- **Discussions that name it:** [1](https://github.com/mxgmn/MarkovJunior/issues/73) · [2](https://github.com/mxgmn/MarkovJunior/issues/12) · [3](https://github.com/mxgmn/MarkovJunior/issues/11)

### WaveFunctionCollapse (WFC)

**classical-method** · by Maxim Gumin and community ports · needs about 0.1 GB of memory (estimate) · runs on cpu, browser, phone · licence: MIT · released 2016-09 · active

- **What it does:** A constraint-propagation algorithm that fills a grid with tiles or pixels that are locally consistent with an example or a tile adjacency set; ports exist for Unity, Python, Rust and the browser.
- **Good at:** Cities, dungeons, textures and hex maps that obey adjacency rules; trivial hardware needs.
- **Weak at:** Global structure (goals, pacing) is not controlled and contradictions need backtracking.
- **What people say:** Hacker News threads repeatedly praise WFC; a 2026 hex-map write-up drew 580 points, with a commenter reporting bitfield superposition states made recomputing a chunk faster than backtracking.
- **Links:** [Repo](https://github.com/mxgmn/WaveFunctionCollapse)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47311815) · [2](https://news.ycombinator.com/item?id=12612246)
- **Popularity:** 25,589 GitHub stars
- **Discussions that name it:** [1](https://github.com/mxgmn/WaveFunctionCollapse/issues/3) · [2](https://github.com/mxgmn/WaveFunctionCollapse/pull/10) · [3](https://github.com/mxgmn/WaveFunctionCollapse/issues/25) · [4](https://github.com/mxgmn/WaveFunctionCollapse/issues/19) · [5](https://github.com/mxgmn/WaveFunctionCollapse/issues/74)

### Flan-T5 level-generation fine-tunes

**neural-model** · by Wasserstern (community) · small to base (about 0.08B-0.25B) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: not stated on the card · released 2024-07 · stale

- **What it does:** Small Flan-T5 models trained to generate levels as text for puzzle-style games.
- **Good at:** A reminder that a very small seq2seq model can emit a level grid.
- **Weak at:** Little documentation and no clear licence.
- **Research note (no link, unverified):** Near-zero downloads and no discussion.
- **Links:** [Hugging Face](https://huggingface.co/Wasserstern/flant5-finetune-levelgeneration)
- **Popularity:** 110 recent downloads

### MarioGPT

**neural-model** · by Shyam Sudhakaran et al. · ~0.1B (distilgpt2) params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2023-02 · stale

- **What it does:** A fine-tuned distilgpt2 that generates Super Mario Bros levels as text from natural-language prompts (for example, many pipes, few enemies), with a novelty-search sampler.
- **Good at:** Text-controlled level snippets in a tiny model.
- **Weak at:** Only Mario-style levels; no recent updates.
- **What people say:** Hacker News commenters in the main thread argued classical heuristics like Spelunky's already do procedural levels more cheaply and offline, and noted the output looked unhuman.
- **Links:** [Hugging Face](https://huggingface.co/shyamsn97/Mario-GPT2-700-context-length) · [Repo](https://github.com/shyamsn97/mario-gpt) · [Paper](https://arxiv.org/abs/2302.05981)
- **Discussion:** [1](https://news.ycombinator.com/item?id=34802287)
- **Popularity:** 1,155 GitHub stars · 14 Hugging Face likes · 697 recent downloads · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=34805081) · [2](https://github.com/shyamsn97/mario-gpt/issues/13) · [3](https://github.com/shyamsn97/mario-gpt/issues/10)

### PCGRL (gym-pcgrl)

**library** · by Ahmed Khalifa et al. · small RL policies params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia · licence: MIT · released 2020-01 · stale

- **What it does:** A Gym environment where an RL agent learns to edit a level step by step (add, remove or change tiles) to satisfy a design objective.
- **Good at:** Training generators with controllable constraints and playability checks.
- **Weak at:** Old Gym dependency and research prototype quality.
- **Research note (no link, unverified):** No forum thread read; the repo is cited as the standard PCG-via-RL benchmark.
- **Links:** [Repo](https://github.com/amidos2006/gym-pcgrl) · [Paper](https://arxiv.org/abs/2001.09212)
- **Popularity:** 135 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/amidos2006/gym-pcgrl/issues/8)

## Where to watch

- r/proceduralgeneration and r/gamedev
- mxgmn GitHub repos
- ProcGen and PCG workshops on arXiv
- Hugging Face search for 'level generation' and 'sprite'
- Godot and Unity asset libraries
