# NPC dialogue fine-tunes

*Family: [Robotics, games & simulation](README.md) · 12 entries · maturity: early · researched 2026-12-02*

Small language models tuned to speak as a game character and, in the newer cases, to pick game actions in the same turn.

**Uses:** Talkable NPCs in indie games running offline; Skyrim and Fallout 4 voice-chat mods; Text-adventure and roleplay narration; Structured NPC decisions (speak, trade, attack) from a character sheet

## State of play

There is no single winning NPC model. Most deployments take a generic 3-8B instruct model in GGUF form and run it through a game-engine plugin (NobodyWho for Godot, Unity, Flutter and others; LLMUnity for Unity; godot-llm for Godot). A few purpose-built fine-tunes exist: Gigax NPC-LLM (2024, steps NPCs with a single pass and custom actions), Mantella's Llama 3 8B for Skyrim, NVIDIA's Nemotron-Mini-4B (distilled for NVIDIA ACE roleplay and function calling) and the new Rein-NPC-4B (Qwen3.5-4B tuned for typed decisions). Latitude's Wayfarer and Muse are narrative and text-adventure tunes that fit in 16 GB. Community sentiment in Hacker News threads is positive about the idea (and negative about AI use in indie games from some audiences), while testing finds NPCs easy to trick into revealing secrets. Open problems are keeping characters consistent over long sessions, enforcing game rules, and the memory cost of running a model next to the game.

## What's still missing

No permissively licensed model enforces game rules and long-term character memory well; small 1-2B NPC tunes with structured actions are scarce, and no standard NPC evaluation exists.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Distil-NPC (Gemma 3 270M and 1B)](#distil-npc-gemma-3-270m-and-1b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, apple, phone | Gemma terms (gated, check commercial use) | maintained |
| [FunctionGemma 270M game fine-tune](#functiongemma-270m-game-fine-tune) | neural-model | 0.5 GB | ≤16 GB | browser, cpu, phone | Gemma terms | maintained |
| [godot-llm](#godot-llm) | library | 2 GB | ≤16 GB | cpu, nvidia, amd | MIT | maintained |
| [LLM for Unity (LLMUnity)](#llm-for-unity-llmunity) | library | 2 GB | ≤16 GB | cpu, nvidia, apple, phone | Apache-2.0 | active |
| [Mantella (Skyrim and Fallout 4 mod)](#mantella-skyrim-and-fallout-4-mod) | tool-app | 6 GB | ≤16 GB | nvidia, cpu | AGPL-3.0 source; the mod is a free download on Nexus Mods | active |
| [Nemotron-Mini-4B-Instruct](#nemotron-mini-4b-instruct) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | NVIDIA Open Model License (a NVIDIA community licence PDF is also linked on the card) | maintained |
| [NobodyWho](#nobodywho) | library | 1 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | EUPL-1.2 | active |
| [Rein-NPC-4B](#rein-npc-4b) | neural-model | 3 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | active |
| [Wayfarer and Muse (Latitude / AI Dungeon)](#wayfarer-and-muse-latitude--ai-dungeon) | neural-model | 8 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 | maintained |
| [GameSoul-AI-NPC-4B](#gamesoul-ai-npc-4b) | neural-model | 3 GB | ≤16 GB | nvidia, apple | Apache-2.0 | stale |
| [Gigax NPC-LLM (3.8B / 7B)](#gigax-npc-llm-38b--7b) | neural-model | 3 GB | ≤16 GB | nvidia, cpu, apple | MIT (3.8B), Apache-2.0 (7B) | stale |
| [Mantella-Skyrim-Llama-3-8B](#mantella-skyrim-llama-3-8b) | neural-model | 5 GB | ≤16 GB | nvidia, apple, cpu | Apache-2.0 (Hub tag; the base Llama 3 licence terms may also apply) | stale |

## Entries

### Distil-NPC (Gemma 3 270M and 1B)

**neural-model** · by Distil Labs · 0.27B and 1.0B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Gemma terms (gated, check commercial use) · released 2025-10 · maintained

- **What it does:** Tiny Gemma 3 fine-tunes distilled from a larger teacher to answer in NPC voice for game dialogue, small enough for phones and CPUs.
- **Good at:** Fast in-engine inference at near-zero memory cost.
- **Weak at:** Short context and shallow memory; Gemma licence restricts some uses.
- **Research note (no link, unverified):** Low Hub traffic (tens to a few hundred downloads).
- **Links:** [Hugging Face](https://huggingface.co/distil-labs/Distil-NPC-gemma-3-1b-it)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 3 1B (instruction-tuned)](../tiny-tinyml-on-device/tiny-language-models-100-600m.md#gemma-3-1b-instruction-tuned)
- **Popularity:** 5 Hugging Face likes · 33 recent downloads · licence on record: gemma

### FunctionGemma 270M game fine-tune

**neural-model** · by Xenova (Hugging Face) · 0.27B params · needs about 0.5 GB of memory (estimate) · runs on browser, cpu, phone · licence: Gemma terms · released 2025-12 · maintained

- **What it does:** A FunctionGemma-270M model fine-tuned to turn text into physics-playground function calls, shipped as ONNX for in-browser WebGPU demos.
- **Good at:** Shows that a 270M model can drive game actions through function calls entirely in the browser.
- **Weak at:** A demo-grade fine-tune for one scenario.
- **Research note (no link, unverified):** About 10.9K downloads and several community Spaces on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/Xenova/functiongemma-270m-game)
- **Popularity:** 7 Hugging Face likes · 149 recent downloads · licence on record: gemma

### godot-llm

**library** · by Adriankhl (community) · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: MIT · released 2024 · maintained

- **What it does:** A Godot GDExtension adding GdLlama, GdEmbedding, GDLlava and an LlmDB node for local text generation, embeddings and vision with GGUF models.
- **Good at:** Direct control of llama.cpp inside Godot scenes.
- **Weak at:** Less maintained than NobodyWho and lacks tool-calling helpers.
- **Links:** [Repo](https://github.com/Adriankhl/godot-llm)
- **Popularity:** 251 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=38528166) · [2](https://news.ycombinator.com/item?id=37854216) · [3](https://github.com/Adriankhl/godot-llm/issues/2) · [4](https://github.com/Adriankhl/godot-llm/issues/12) · [5](https://github.com/Adriankhl/godot-llm/issues/7) · [6](https://github.com/Adriankhl/godot-llm/issues/4)

### LLM for Unity (LLMUnity)

**library** · by UndreamAI · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple, phone · licence: Apache-2.0 · released 2023 · active

- **What it does:** A Unity package built on LlamaLib (llama.cpp) for creating characters that talk through local LLMs.
- **Good at:** Plug-and-play characters inside Unity with the Asset Store listing.
- **Weak at:** Unity only.
- **Research note (no link, unverified):** The README lists games using it.
- **Links:** [Repo](https://github.com/undreamai/LLMUnity)
- **Popularity:** 1,743 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/undreamai/LLMUnity/issues/202) · [2](https://github.com/undreamai/LLMUnity/issues/286) · [3](https://github.com/undreamai/LLMUnity/issues/294)

### Mantella (Skyrim and Fallout 4 mod)

**tool-app** · by art-from-the-machine · needs about 6 GB of memory (estimate) · runs on nvidia, cpu · licence: AGPL-3.0 source; the mod is a free download on Nexus Mods · released 2023-09 · active

- **What it does:** Talk to Skyrim and Fallout 4 NPCs by voice: speech-to-text (Moonshine or Whisper), any LLM (local or API) and text-to-speech.
- **Good at:** The most polished consumer example of local LLM NPCs, with local or cloud model choice.
- **Weak at:** Game-specific; needs voice-pipeline setup.
- **What people say:** In the Show HN thread the author said they were downvoted heavily elsewhere for suggesting AI is the future of RPGs; the project nonetheless became the reference for this niche.
- **Links:** [Repo](https://github.com/art-from-the-machine/Mantella) · [Home](https://art-from-the-machine.github.io/Mantella/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37370815)
- **Popularity:** 429 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Mantella is a Skyrim and Fallout 4 mod which allows you to naturally speak to NPCs using speech-to-text (Moonshine / Whisper), LLMs, and text-to-speech (Piper / xVASynth / XTTS).” [source](https://github.com/art-from-the-machine/Mantella)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47236337) · [2](https://news.ycombinator.com/item?id=45196348) · [3](https://news.ycombinator.com/item?id=49527381)

### Nemotron-Mini-4B-Instruct

**neural-model** · by NVIDIA · 4B params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: NVIDIA Open Model License (a NVIDIA community licence PDF is also linked on the card) · released 2024-09 · maintained

- **What it does:** A distilled, pruned 4B model optimised for roleplay, retrieval and function calling; the foundation of the on-device model in NVIDIA ACE for game characters.
- **Good at:** Fast on RTX GPUs and designed for NPC use with function calling.
- **Weak at:** Weaker than 2025-26 4B models; licence is not Apache/MIT.
- **Research note (no link, unverified):** Over 240,000 downloads on the Hub, mostly via quantizations.
- **Links:** [Hugging Face](https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct)
- **Popularity:** 188 Hugging Face likes · 246,320 recent downloads · licence on record: other
- **When to use it, from the project's page** (picked by a model, not rewritten): “This instruct model is optimized for roleplay, RAG QA, and function calling in English.” [source](https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct)

### NobodyWho

**library** · by nobodywho-ooo · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: EUPL-1.2 · released 2024-12 · active

- **What it does:** A llama.cpp-based inference library with bindings for Godot, Unity, Flutter, React Native, Swift and Python that loads any GGUF model for chat, tool calls, embeddings, reranking and structured decisions.
- **Good at:** A single local-LLM plugin across engines; Godot users get it from the Asset Library.
- **Weak at:** EUPL-1.2 is copyleft and Godot has no iOS export.
- **What people say:** Introduced on Hacker News as 'running local LLMs inside Godot'; recently the Hub hosts a NobodyWho organisation with small GGUF models such as Qwen3 0.6B and Gemma 4 E2B for game use.
- **Links:** [Hugging Face](https://huggingface.co/NobodyWho/Qwen_Qwen3-0.6B-GGUF) · [Repo](https://github.com/nobodywho-ooo/nobodywho)
- **Family** (as declared on Hugging Face): quantized from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42387961)
- **Popularity:** 1,718 GitHub stars · 1 Hugging Face likes · 3,041 recent downloads · licence on record: EUPL-1.2

### Rein-NPC-4B

**neural-model** · by jmc0 (community) · 4B text (5.3B with vision tower) params · needs about 3 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A Qwen3.5-4B fine-tune that, given a character and a list of allowed actions, replies in character and chooses a typed action in one pass. GGUF builds in bf16, Q8_0 and Q4_K_M are provided with a browser playground.
- **Good at:** NPCs that act as well as talk: the maker reports the right action was chosen on nearly every turn in a ten-character test; it is small enough for a laptop GPU.
- **Weak at:** Brand new; the evaluation is the author's own and covers short interactions.
- **Research note (no link, unverified):** Quant makers such as Bartowski quickly published GGUFs and the repo already has thousands of downloads.
- **Links:** [Hugging Face](https://huggingface.co/jmc0/Rein-NPC-4B)
- **Family** (as declared on Hugging Face): fine-tuned from [Small instruct LLM with constrained decoding (Qwen3.5, Gemma 4 E2B/E4B)](../documents-text/zero-shot-and-few-shot-text-classification.md#small-instruct-llm-with-constrained-decoding-qwen35-gemma-4-e2be4b)
- **Popularity:** 4 Hugging Face likes · 1,887 recent downloads · licence on record: apache-2.0

### Wayfarer and Muse (Latitude / AI Dungeon)

**neural-model** · by Latitude Games · 12B (24B and 70B siblings exist but do not fit 16 GB comfortably) params · needs about 8 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 · released 2025-01 · maintained

- **What it does:** Mistral-Nemo-based narrative models trained for text adventure and roleplay, with Wayfarer 2 adding harder stakes and failure states.
- **Good at:** Second-person adventure narration and gritty pacing from AI Dungeon's maker.
- **Weak at:** Narrator rather than a structured-action NPC; 12B at Q4 uses about 8 GB.
- **Research note (no link, unverified):** The GGUF repository has far more downloads than the safetensors repo, so most people run quantizations; a large merge ecosystem builds on it.
- **Links:** [Hugging Face](https://huggingface.co/LatitudeGames/Wayfarer-12B)
- **Family** (as declared on Hugging Face): fine-tuned from [mistralai/Mistral-Nemo-Base-2407](https://huggingface.co/mistralai/Mistral-Nemo-Base-2407)
- **Popularity:** 225 Hugging Face likes · 282 recent downloads · licence on record: apache-2.0

### GameSoul-AI-NPC-4B

**neural-model** · by NewOrigin · 4B LoRA adapter on Qwen3-4B params · needs about 3 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2025-07 · stale

- **What it does:** A LoRA fine-tune of Qwen3-4B for game NPCs with RAG and MCP tool-use hooks, bilingual English and Chinese, aimed at Unity, Unreal and Cocos.
- **Good at:** Chinese plus English NPC dialogue; tool-call style.
- **Weak at:** Tiny user base; adapter must be merged onto a 4-bit Qwen3-4B.
- **Research note (no link, unverified):** Only about 74 downloads on the Hub.
- **Links:** [Hugging Face](https://huggingface.co/NewOrigin/GameSoul-AI-NPC-4B-v0.1)
- **Family** (as declared on Hugging Face): adapter on [unsloth/qwen3-4b-unsloth-bnb-4bit](https://huggingface.co/unsloth/qwen3-4b-unsloth-bnb-4bit)
- **Popularity:** 4 Hugging Face likes · 15 recent downloads · licence on record: apache-2.0
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The model may inherit biases from pre-training or fine-tuning data, including cultural stereotypes, sexual content, gender bias, and character behavior patterns.” “Filtering of outputs is recommended, especially when deployed in systems involving minors.” [source](https://huggingface.co/NewOrigin/GameSoul-AI-NPC-4B-v0.1)

### Gigax NPC-LLM (3.8B / 7B)

**neural-model** · by Gigax Games · 3.8B (Phi-3 based); 7.2B (Mistral based) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT (3.8B), Apache-2.0 (7B) · released 2024-04 · stale

- **What it does:** Fine-tuned small models that read a text description of a 3D scene and reply with whitespace-separated function calls like greet, grab or say, so an NPC steps in a single LLM pass; GGUF versions run on CPU.
- **Good at:** A compact action grammar designed to be cheaper than JSON.
- **Weak at:** Older base models; development appears paused.
- **What people say:** In the Show HN thread, readers asked for more tutorials and suggested multimodal agents as the real goal; the authors said they were working with the Cubzh engine on demos.
- **Links:** [Hugging Face](https://huggingface.co/Gigax/NPC-LLM-3_8B) · [Repo](https://github.com/GigaxGames/gigax)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40212925) · [2](https://news.ycombinator.com/item?id=40586495)
- **Popularity:** 346 GitHub stars · 26 Hugging Face likes · 180 recent downloads · licence on record: mit

### Mantella-Skyrim-Llama-3-8B

**neural-model** · by art-from-the-machine · 8B params · needs about 5 GB of memory (estimate) · runs on nvidia, apple, cpu · licence: Apache-2.0 (Hub tag; the base Llama 3 licence terms may also apply) · released 2024-04 · stale

- **What it does:** A Llama 3 8B fine-tune for Skyrim-style NPC conversation that pairs with the Mantella mod.
- **Good at:** Staying in a medieval-fantasy voice at 8B.
- **Weak at:** Older Llama 3 base; users often prefer newer general models.
- **What people say:** Mod users generally swap in their own preferred model; the Hub shows modest downloads and several community abliterated variants.
- **Links:** [Hugging Face](https://huggingface.co/art-from-the-machine/Mantella-Skyrim-Llama-3-8B) · [Repo](https://github.com/art-from-the-machine/Mantella)
- **Family** (as declared on Hugging Face): fine-tuned from [unsloth/llama-3-8b-Instruct-bnb-4bit](https://huggingface.co/unsloth/llama-3-8b-Instruct-bnb-4bit)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37370815)
- **Popularity:** 429 GitHub stars · 5 Hugging Face likes · 144 recent downloads · licence on record: apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “This fine-tune of Meta's Llama 3 8B Instruct model is intended to be used as a custom-tailored model for the Mantella Skyrim mod.” [source](https://huggingface.co/art-from-the-machine/Mantella-Skyrim-Llama-3-8B)
- **Discussions that name it:** [1](https://github.com/art-from-the-machine/Mantella/pull/70)

## Where to watch

- Hugging Face search for 'npc' and 'roleplay game' models
- Nexus Mods AI-NPC mods and the Mantella Discord
- nobodywho-ooo and undreamai GitHub orgs
- r/LocalLLaMA and r/gamedev
- NVIDIA ACE developer blog
- arXiv work on prompt-injection of LLM NPCs
