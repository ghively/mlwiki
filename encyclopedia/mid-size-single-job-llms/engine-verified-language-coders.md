# Engine-verified language coders

*Family: [Mid-size single-job LLMs](README.md) · 8 entries · maturity: early · researched 2026-12-02*

Code models tuned for one engine, framework or DSL and trained or scored by actually running the real compiler or engine rather than by text similarity.

**Uses:** Godot/GDScript help; Rust, Houdini VEX or Roblox Luau specialists; Reward models for reinforcement-learning on code

## State of play

The only clearly engine-judged open small coder found is Estragon-9B, a one-person Godot project that uses headless Godot as the reinforcement-learning reward and as the eval judge, and it publishes its harness. Other single-language specialists exist (Strand-Rust-Coder, Houdini VEX, Roblox Luau) but mostly verify by peer-model ranking or by author claims. In neighbouring categories the same pattern shows up with Blender (Spark-X2.6 and Maris3D) and Lean (Goedel-Code-Prover), where a real checker gates training. The practical middle path many people use is a general 9B coder plus an engine MCP server so the agent sees real errors. Larger Godot models such as Godoter-27B (16.5 GB at Q4) do not fit 16 GB and are left out.

## What's still missing

No open small model for Unity C#, Unreal Blueprints or C++, shader languages, or game-engine DSLs beyond Godot with real engine-in-the-loop training; Verilog and Dafny/Verus specialists found had broken or empty model cards.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Estragon-9B](#estragon-9b) | neural-model | 8 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [GDScript Toolkit (gdlint, gdformat)](#gdscript-toolkit-gdlint-gdformat) | classical-method | ? | ? | cpu | MIT | maintained |
| [Gemma-4-E4B Godot (bekoozkan)](#gemma-4-e4b-godot-bekoozkan) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Godot Engine headless mode](#godot-engine-headless-mode) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Godot MCP servers (godot-mcp and godot-ai)](#godot-mcp-servers-godot-mcp-and-godot-ai) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT (both) | active |
| [Qwen3-8B Houdini VEX v11](#qwen3-8b-houdini-vex-v11) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Strand-Rust-Coder-14B-v1](#strand-rust-coder-14b-v1) | neural-model | 10 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [R1-Distill-Qwen-14B Roblox Luau](#r1-distill-qwen-14b-roblox-luau) | neural-model | 10 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | stale |

## Entries

### Estragon-9B

**neural-model** · by Blugart (solo author) · 9.0B params · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-08 · active

- **What it does:** Qwen3.5-9B fine-tuned (about 20K parse-checked SFT pairs, then GRPO) as a Godot 4.7 / GDScript specialist. The reward is a headless Godot binary that must parse the file and pass runtime assertions in the engine. Non-thinking model: thinking must be switched off.
- **Good at:** Writes current Godot 4 GDScript instead of mixing in Godot 3 syntax; the build, eval harness and task sets are all open.
- **Weak at:** Single author; the benchmark is the author's own. 4-bit loses noticeable accuracy compared with Q5_K_M or Q8, so use 5-bit or higher (6.5 GB). Ollama cannot disable thinking at model level, so you must pass --think=false.
- **Research note (no link, unverified):** The project README states the motivation plainly: small local models write confidently wrong GDScript, usually Godot 3 syntax with Godot 4 sprinkled in, because training data is contaminated with pre-4.0 code.
- **Links:** [Hugging Face](https://huggingface.co/Blugart/estragon-9b) · [Repo](https://github.com/blugart-dev/estragon)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3.5 small family (0.8B, 2B, 4B, 9B) and Qwen3-4B-Instruct-2507](../agents-safety/tool-function-calling-small-llms.md#qwen35-small-family-08b-2b-4b-9b-and-qwen3-4b-instruct-2507)
- **Popularity:** 4 GitHub stars · 2 Hugging Face likes · 34 recent downloads · licence on record: apache-2.0

### GDScript Toolkit (gdlint, gdformat)

**classical-method** · by community (Scony) · memory need unknown · runs on cpu · licence: MIT · released 2019-11 · maintained

- **What it does:** Parser, linter and formatter for GDScript: a cheap non-neural syntax check before the engine is launched.
- **Good at:** Fast first gate to throw away invalid model output.
- **Weak at:** Does not catch runtime or API-version errors.
- **Links:** [Repo](https://github.com/Scony/godot-gdscript-toolkit)
- **Popularity:** 1,634 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Scony/godot-gdscript-toolkit/issues/191) · [2](https://github.com/Scony/godot-gdscript-toolkit/issues/186) · [3](https://github.com/Scony/godot-gdscript-toolkit/issues/250) · [4](https://github.com/Scony/godot-gdscript-toolkit/pull/8)

### Gemma-4-E4B Godot (bekoozkan)

**neural-model** · by community (bekoozkan) · 8.0B total (4B effective) params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** Google Gemma-4-E4B-it fine-tuned for Godot and GDScript questions. Only an F16 GGUF and a multimodal projector are published, so quantize it yourself to fit modest cards.
- **Good at:** Small effective size once quantized and keeps Gemma's image input.
- **Weak at:** No stated engine check, thin card, and the only published file is the 16 GB F16 build.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/bekoozkan/godot-gemma-4-e4b-it-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Gemma 4 (E2B, E4B, 12B, 26B-A4B)](../agents-safety/tool-function-calling-small-llms.md#gemma-4-e2b-e4b-12b-26b-a4b)
- **Popularity:** 13 Hugging Face likes · 3,331 recent downloads · licence on record: apache-2.0

### Godot Engine headless mode

**tool-app** · by Godot Foundation · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2014-01 · active

- **What it does:** Run Godot without a window to parse scripts, execute assertions and use the exit code as a pass/fail judge. Estragon uses it as its reward and eval judge.
- **Good at:** A free, exact verifier: either the GDScript runs and passes its assertions or it does not.
- **Weak at:** You must write the assertions; slower per sample than a text metric.
- **Research note (no link, unverified):** The pattern is documented in the Estragon repo.
- **Links:** [Repo](https://github.com/godotengine/godot)
- **Popularity:** 121,370 GitHub stars · licence on record: MIT

### Godot MCP servers (godot-mcp and godot-ai)

**tool-app** · by community · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT (both) · released 2025 · active

- **What it does:** Model Context Protocol servers that let a coding agent launch the editor, run a project and read errors, giving any local model an engine feedback loop.
- **Good at:** Turns a general small coder into an engine-checked one without fine-tuning.
- **Weak at:** Needs an agent that handles MCP tools; small models may mis-call them.
- **Research note (no link, unverified):** Star counts (about 6.9k and 3.8k) show broad use.
- **Links:** [Repo](https://github.com/Coding-Solo/godot-mcp)
- **Popularity:** 6,863 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Godot MCP enables AI agents to launch the Godot editor, run projects, capture debug output, and control project execution.” [source](https://github.com/Coding-Solo/godot-mcp)
- **Discussions that name it:** [1](https://github.com/Coding-Solo/godot-mcp/issues/20) · [2](https://github.com/Coding-Solo/godot-mcp/issues/37) · [3](https://github.com/Coding-Solo/godot-mcp/issues/64) · [4](https://github.com/Coding-Solo/godot-mcp/pull/67)

### Qwen3-8B Houdini VEX v11

**neural-model** · by community (Anshul Vashist) · 8.2B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-09 · active

- **What it does:** Qwen3-8B fine-tuned for SideFX Houdini VEX, with a stated compiler-in-the-loop pass against SideFX's vcc compiler to remove syntax errors and invented function signatures. Has a direct mode and a thinking mode.
- **Good at:** Rare coverage of a closed-engine DSL used in film and games; compiler checks reduce hallucinated functions.
- **Weak at:** Marketing-heavy card with no independent evaluation; single author.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/anshulVashist/Qwen3-8B-Houdini-VEX-v11)
- **Family** (as declared on Hugging Face): quantized from [unsloth/Qwen3-8B](https://huggingface.co/unsloth/Qwen3-8B)
- **Popularity:** 5 Hugging Face likes · 465 recent downloads · licence on record: apache-2.0

### Strand-Rust-Coder-14B-v1

**neural-model** · by Fortytwo Network · 14.8B params · needs about 10 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** Qwen2.5-Coder-14B fine-tuned on about 191K synthetic Rust examples produced and ranked by several models through the maker's peer-consensus 'swarm inference'. GGUF builds exist.
- **Good at:** Rust-specific idioms such as Result/Option and ownership patterns, with a 4-bit build around 9 GB.
- **Weak at:** The card describes peer validation by models, not a compiler run on every example, so it is only loosely engine-verified; older Qwen2.5 base.
- **Research note (no link, unverified):** Over 200 likes on HF.
- **Links:** [Hugging Face](https://huggingface.co/Fortytwo-Network/Strand-Rust-Coder-14B-v1) · [Home](https://huggingface.co/blog/Fortytwo-Network/strand-rust-coder-tech-report)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen2.5-Coder-14B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct)
- **Popularity:** 214 Hugging Face likes · 660 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Strand-Rust-Coder-14B-v1 is the first domain-specialized Rust language model created through Fortytwo’s Swarm Inference, a decentralized AI architecture where multiple models collaboratively generate, validate, and rank outputs through peer consensus.” [source](https://huggingface.co/Fortytwo-Network/Strand-Rust-Coder-14B-v1)

### R1-Distill-Qwen-14B Roblox Luau

**neural-model** · by TorpedoSoftware · 14.8B params · needs about 10 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-03 · stale

- **What it does:** DeepSeek-R1-Distill-Qwen-14B fine-tuned on a Roblox API dump and a large Luau code corpus. Smaller 1B and 0.5B Luau models also exist.
- **Good at:** Domain knowledge of Roblox services and Luau idioms.
- **Weak at:** No engine verification stated; reasoning base is older.
- **Research note (no link, unverified):** Low download counts.
- **Links:** [Hugging Face](https://huggingface.co/TorpedoSoftware/R1-Distill-Qwen-14B-Roblox-Luau)
- **Family** (as declared on Hugging Face): fine-tuned from [DeepSeek-R1-Distill-Qwen-14B](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#deepseek-r1-distill-qwen-14b)
- **Popularity:** 4 Hugging Face likes · 161 recent downloads · licence on record: mit

## Where to watch

- Blugart/estragon repo
- r/godot and r/LocalLLaMA
- Hugging Face searches for GDScript, VEX, Luau and Verilog fine-tunes
- Godot and Blender MCP server repos
