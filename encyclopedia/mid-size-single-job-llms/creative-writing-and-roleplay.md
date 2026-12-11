# Creative writing and roleplay

*Family: [Mid-size single-job LLMs](README.md) · 22 entries · maturity: moving-fast · researched 2026-12-02*

Language models tuned (or steered) to write fiction, run text adventures and hold in-character conversations with a distinctive voice instead of the stock assistant tone.

**Uses:** Interactive fiction and text adventures; Character roleplay in SillyTavern or KoboldCpp; Drafting prose with fewer cliches; Private offline storytelling

## State of play

The scene is run by individual tuners and merge makers who ship GGUFs the same week a base model lands (Gryphe, TheDrummer, LatitudeGames, SicariusSicariiStuff, ArliAI, DavidAU). The 2026 base of choice is Gemma 4 (12B dense and the 26B-A4B MoE) and Qwen3.5/3.8, while Mistral-Nemo 12B merges from 2024 such as Mag-Mell are still described by users as unbeaten at their size. A new trick is the Gryphe StyleTune, which trains only the lm_head tensor so the voice changes but the model's abilities stay intact. Frontends (SillyTavern, KoboldCpp) and samplers (DRY, XTC, antislop phrase banning) matter as much as the weights. Open problems: long-range consistency (characters swapping actions), thinking-mode overthinking on RP finetunes, no trustworthy neutral way to compare these models, and the largest new MoE roleplay models (for example a 39.8B-A2.5B antislop finetune) do not fit 16 GB.

## What's still missing

There is no neutral, reproducible way to compare roleplay models; most evidence is the author's own blind tests or user threads. Newer MoE roleplay models above 24B total parameters (for example a 39.8B-A2.5B antislop finetune) do not fit 16 GB at Q4. Long-range consistency (who did what, what a character knows) still degrades quickly in small models. A second pass found no neutral way to rank the hundreds of roleplay merges either; the Hub "roleplay" search is dominated by older Llama-2/3 LoRAs and NSFW fine-tunes of unclear provenance.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AntiSlop sampler](#antislop-sampler) | library | <1 MB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [creative-writing-control-vectors-v3.0](#creative-writing-control-vectors-v30) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Cydonia-24B-v4.3](#cydonia-24b-v43) | neural-model | 15 GB | ≤16 GB | nvidia, amd, apple, cpu | not stated on card; base Mistral-Small-3.2-24B-Instruct is Apache-2.0 | active |
| [DRY and XTC samplers (llama.cpp / KoboldCpp)](#dry-and-xtc-samplers-llamacpp--koboldcpp) | classical-method | <1 MB | ≤16 GB | cpu, nvidia, amd, apple | MIT (llama.cpp); AGPL-3.0 (KoboldCpp) | active |
| [Gemma-4-12B-it](#gemma-4-12b-it) | neural-model | 7 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Gemma-4-12B-StyleTune](#gemma-4-12b-styletune) | neural-model | 7.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 (as on the 26B sibling card; Gemma 4 is Apache-2.0) | active |
| [Gemma-4-26B-A4B-StyleTune-V2](#gemma-4-26b-a4b-styletune-v2) | neural-model | 15 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Impish_Bloodmoon_12B](#impish_bloodmoon_12b) | neural-model | 7 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [KoboldCpp](#koboldcpp) | tool-app | <1 MB | ≤16 GB | cpu, nvidia, amd, apple | AGPL-3.0 | active |
| [MN-12B-Mag-Mell-R1](#mn-12b-mag-mell-r1) | neural-model | 7.5 GB | ≤16 GB | cpu, nvidia, amd, apple | not declared on the card (a thread asks); Mistral Nemo base is Apache-2.0 | maintained |
| [Muse-12B](#muse-12b) | neural-model | 7.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Qwen3-4B-RPG-Roleplay-V2](#qwen3-4b-rpg-roleplay-v2) | neural-model | 2.6 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | MIT | maintained |
| [Rocinante-X-12B-v1](#rocinante-x-12b-v1) | neural-model | 7.5 GB | ≤16 GB | cpu, nvidia, amd, apple | not stated on card; base Mistral-Nemo-Instruct-2407 is Apache-2.0 | active |
| [SillyTavern](#sillytavern) | tool-app | <1 MB | ≤16 GB | cpu, phone | AGPL-3.0 | active |
| [Wayfarer-2-12B](#wayfarer-2-12b) | neural-model | 7.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Darkest-muse-v1](#darkest-muse-v1) | neural-model | 6.5 GB | ≤16 GB | cpu, nvidia, amd, apple | card says Apache-2.0 although the base is Gemma 2 (check Gemma terms) | stale |
| [Gemma 3 27B-it QAT (Q4_0)](#gemma-3-27b-it-qat-q4_0) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Gemma terms | superseded |
| [magnum-v4-12b](#magnum-v4-12b) | neural-model | 7.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | superseded |
| [magnum-v4-27b (Q4_K_M)](#magnum-v4-27b-q4_k_m) | neural-model | 18 GB | 32 GB class | nvidia, apple, amd, cpu | Gemma terms | stale |
| [Mistral-Nemo-12B-ArliAI-RPMax v1.2/v1.3](#mistral-nemo-12b-arliai-rpmax-v12v13) | neural-model | 7.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | stale |
| [Peach-9B-8k-Roleplay and Peach-2.0-9B-8k-Roleplay](#peach-9b-8k-roleplay-and-peach-20-9b-8k-roleplay) | neural-model | 5.8 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | stale |
| [Skyfall-36B-v2 (Q4_K_M)](#skyfall-36b-v2-q4_k_m) | neural-model | 24 GB | 32 GB class | nvidia, apple, amd, cpu | other (see model card) | stale |

## Entries

### AntiSlop sampler

**library** · by sam-paech · needs about <1 MB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024 · maintained

- **What it does:** A sampler that backtracks and retries with adjusted probabilities when the model writes a banned word or phrase ('testament', 'tapestry'); KoboldCpp built in phrase banning from it in v1.76.
- **Good at:** Removing known overused phrases from any local model.
- **Weak at:** It only blocks listed phrases; it does not change the underlying style the way a StyleTune does.
- **What people say:** Users present the AntiSlop sampler as a way to suppress overused phrases at inference by backtracking when a banned phrase appears, and several of these posts are written in the voice of its authors. A GitHub question asks how backtracking stays correct without restoring the KV cache for tokens after the banned sequence.
- **Links:** [Repo](https://github.com/sam-paech/antislop-sampler)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48351560) · [2](https://news.ycombinator.com/item?id=46403634) · [3](https://github.com/sam-paech/antislop-sampler/issues/4)
- **Popularity:** 361 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “The AntiSlop sampler uses a backtracking mechanism to go back and retry with adjusted token probabilities when it encounters a disallowed word or phrase.” [source](https://github.com/sam-paech/antislop-sampler)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46162899) · [2](https://news.ycombinator.com/item?id=45836638) · [3](https://github.com/sam-paech/antislop-sampler/issues/8)

### creative-writing-control-vectors-v3.0

**library** · by jukofyork · n/a (control vectors) params · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-03 · maintained

- **What it does:** Pre-generated llama.cpp control vectors (GGUF) that nudge a model along creative-writing axes without retraining; each needs its matching de-bias vector. The generator code lives at github.com/jukofyork/control-vectors.
- **Good at:** Steering style on a model you already run, reversible at launch time with --control-vector.
- **Weak at:** Vectors are model-specific and the card's worked example uses a very large model, so check that your small model has a vector.
- **Research note (no link, unverified):** The Hub page is the main documentation.
- **Links:** [Hugging Face](https://huggingface.co/jukofyork/creative-writing-control-vectors-v3.0) · [Repo](https://github.com/jukofyork/control-vectors)
- **Popularity:** 50 GitHub stars · 66 Hugging Face likes · 42,276 recent downloads · licence on record: apache-2.0

### Cydonia-24B-v4.3

**neural-model** · by TheDrummer · 24B params · needs about 15 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: not stated on card; base Mistral-Small-3.2-24B-Instruct is Apache-2.0 · released 2025-12 · active

- **What it does:** A Mistral Small 3.2 24B roleplay finetune. The largest of the Drummer line that still fits a 16 GB card at Q4 (estimate; leaves little room for context).
- **Good at:** More capable character play and prose than 12B models, if you have the memory.
- **Weak at:** Barely fits 16 GB, so context length is limited.
- **Research note (no link, unverified):** It is the most-downloaded Drummer GGUF repo on the Hub, but the card has almost no discussion; the one thread is a language-settings failure report.
- **Links:** [Hugging Face](https://huggingface.co/TheDrummer/Cydonia-24B-v4.3-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Mistral Small 3.2 24B Instruct (vision)](../mid-size-single-job-llms/mid-size-vision-language-models.md#mistral-small-32-24b-instruct-vision)
- **Popularity:** 116 Hugging Face likes · 174,974 recent downloads

### DRY and XTC samplers (llama.cpp / KoboldCpp)

**classical-method** · by community · needs about <1 MB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT (llama.cpp); AGPL-3.0 (KoboldCpp) · released 2024 · active

- **What it does:** Sampling methods that fight repetition (DRY penalises repeated sequences) and boring top choices (XTC sometimes excludes the most likely token). They live in the inference engine, not the model.
- **Good at:** Fixing looping and bland output on small roleplay models at no memory cost.
- **Weak at:** Setting-sensitive: a popular merge's author says XTC broke its output and DRY is only fine if used sparingly.
- **What people say:** The Mag-Mell card tells users XTC was shown to break outputs and DRY should be used sparingly, which matches the general advice to keep the sampler stack small.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp)
- **Discussion:** [1](https://huggingface.co/inflatebot/MN-12B-Mag-Mell-R1)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49311069)

### Gemma-4-12B-it

**neural-model** · by Google DeepMind · 12B params · needs about 7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026 · active

- **What it does:** Dense 12B Gemma 4 chat model with a configurable thinking mode, native system prompt, and text, image and audio input. Google ships an official QAT q4_0 GGUF (6.98 GB), which is why it is the default base for many 2026 roleplay tunes.
- **Good at:** Following long system prompts and character cards, staying coherent with thinking on, and being a clean base for finetunes and abliterations.
- **Weak at:** Out-of-the-box prose is assistant-flavoured; tuners ship StyleTune and similar variants to change the voice.
- **What people say:** A tuner notes Gemma 4 is 'really not a high refusal model' for everyday use. A StyleTune user reports roleplay quality is much better with thinking turned on, and others ask whether native Gemma 4 behaves the same.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-4-12B-it) · [Home](https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-4-12B](https://huggingface.co/google/gemma-4-12B); others here built on it: [Gemma-4-12B-it AEON Abliterated (K4 biprojection)](../mid-size-single-job-llms/abliterated-uncensored-builds.md#gemma-4-12b-it-aeon-abliterated-k4-biprojection), [Gemma-4-12B-StyleTune](../mid-size-single-job-llms/creative-writing-and-roleplay.md#gemma-4-12b-styletune), [Gemma 4 12B-it (bf16)](../vision/small-vision-language-models-image-chat.md#gemma-4-12b-it-bf16)
- **Discussion:** [1](https://huggingface.co/HauhauCS/Gemma-4-E4B-Uncensored-HauhauCS-Aggressive/discussions/30) · [2](https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2/discussions/5)
- **Popularity:** 1,766 Hugging Face likes · 1,544,483 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50374705) · [2](https://news.ycombinator.com/item?id=49912533) · [3](https://news.ycombinator.com/item?id=49308155)

### Gemma-4-12B-StyleTune

**neural-model** · by Gryphe · 12B params · needs about 7.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 (as on the 26B sibling card; Gemma 4 is Apache-2.0) · released 2026 · active

- **What it does:** A Gemma 4 12B finetune where only the lm_head output projection was trained on cliche-free narrative data, so the writing voice changes while every other layer is untouched.
- **Good at:** A different, less stock prose style at 12B size while keeping Gemma's general abilities and tool use.
- **Weak at:** Users report it can overthink on some prompts; the author says the base StyleTune did not do this in his own tests.
- **What people say:** One thread reports heavy overthinking regardless of sampler settings, on the plain StyleTune as well as a Heretic variant. The author replied that his benchmark runs of the base tune showed none.
- **Links:** [Hugging Face](https://huggingface.co/Gryphe/Gemma-4-12B-StyleTune)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma-4-12B-it](../mid-size-single-job-llms/creative-writing-and-roleplay.md#gemma-4-12b-it)
- **Discussion:** [1](https://huggingface.co/Gryphe/Gemma-4-12B-StyleTune/discussions/1)
- **Popularity:** 49 Hugging Face likes · 357 recent downloads · licence on record: apache-2.0

### Gemma-4-26B-A4B-StyleTune-V2

**neural-model** · by Gryphe · 26B MoE (about 4B active) params · needs about 15 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-06 · active

- **What it does:** Same lm_head-only style tune applied to the Gemma 4 26B-A4B MoE; V2 uses a single epoch because the author found a second epoch damaged the MoE. Also available as a 31B version.
- **Good at:** Roleplay and fiction voice with strong system-prompt adherence; users call the thinking-on mode unusually good.
- **Weak at:** Tight on 16 GB: Q4 builds of this MoE are around 16-17 GB, so you need a Q3-class quant or expert offload to system RAM (footprint here is an estimate).
- **What people say:** One user says that with thinking on, roleplay quality is 'simply incredible' and handles adult scenes without censorship. Another says it is the first time a local setup felt comparable to cloud models, running it at Q6.
- **Links:** [Hugging Face](https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2)
- **Family** (as declared on Hugging Face): fine-tuned from [Gemma 4 26B-A4B-it (UD-Q4_K_M)](../mid-size-single-job-llms/small-coding-agents.md#gemma-4-26b-a4b-it-ud-q4_k_m)
- **Discussion:** [1](https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2/discussions/5) · [2](https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2/discussions/7)
- **Popularity:** 105 Hugging Face likes · 1,054 recent downloads · licence on record: apache-2.0

### Impish_Bloodmoon_12B

**neural-model** · by SicariusSicariiStuff · 12B params · needs about 7 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-12 · active

- **What it does:** A 12B roleplay and assistant finetune trained on a large multilingual dataset, with a long, detailed author card about settings.
- **Good at:** Staying coherent and entertaining even at Q3_K_M, per users.
- **Weak at:** Per one user, temperatures below 1 do not work well.
- **What people say:** A user calls it 'straight gold' that holds up at Q3_K_M and is stable unless the sampler settings are extreme. The author replies that it was also tuned as a decent assistant.
- **Links:** [Hugging Face](https://huggingface.co/SicariusSicariiStuff/Impish_Bloodmoon_12B_GGUF)
- **Family** (as declared on Hugging Face): quantized from [SicariusSicariiStuff/Impish_Bloodmoon_12B](https://huggingface.co/SicariusSicariiStuff/Impish_Bloodmoon_12B)
- **Discussion:** [1](https://huggingface.co/SicariusSicariiStuff/Impish_Bloodmoon_12B/discussions/7)
- **Popularity:** 15 Hugging Face likes · 12,925 recent downloads · licence on record: apache-2.0

### KoboldCpp

**tool-app** · by LostRuins · needs about <1 MB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: AGPL-3.0 · released 2023 · active

- **What it does:** One-file llama.cpp-based server with a story-writing UI, antislop phrase banning, sampler options and GGUF support.
- **Good at:** Zero-install local fiction writing and an API for SillyTavern.
- **Weak at:** Differs from vanilla llama.cpp in some flags and templates, which causes confusion.
- **What people say:** Users in the Muse and Mag-Mell threads ask how to format prompts for its generate endpoint and how to fix stop-token interrupts.
- **Links:** [Repo](https://github.com/LostRuins/koboldcpp)
- **Discussion:** [1](https://huggingface.co/LatitudeGames/Muse-12B/discussions/2)
- **Popularity:** 12,442 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “KoboldCpp is free and open-source software for running GGUF large language models (LLMs) on your own computer.” [source](https://github.com/LostRuins/koboldcpp)
- **When to use it, from the project's page** (picked by a model, not rewritten): “Chat with an AI assistant, write stories, roleplay, or connect other apps to a local API.” “Local text generation: Run any GGUF language model to generate text in chat, adventure, instruct, or story writing modes.” [source](https://github.com/LostRuins/koboldcpp)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50252072) · [2](https://news.ycombinator.com/item?id=50115398) · [3](https://github.com/LostRuins/koboldcpp/issues/1272) · [4](https://github.com/LostRuins/koboldcpp/issues/492)

### MN-12B-Mag-Mell-R1

**neural-model** · by inflatebot (community merge) · 12B params · needs about 7.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: not declared on the card (a thread asks); Mistral Nemo base is Apache-2.0 · released 2024-09 · maintained

- **What it does:** A multi-stage mergekit merge of Mistral-Nemo finetunes (Gutenberg, Magnum, Chronos-Gold and others), ChatML format, famous in the roleplay scene.
- **Good at:** Following instructions and staying in character at 12B on modest hardware.
- **Weak at:** Old base; 'special stop token' interruptions in KoboldCpp traced to wrong instruct templates, and cache quantisation can leak tokens. The author warns XTC breaks its output.
- **What people say:** Users say nearly two years on they still have not found a local model in this range that beats it. One reports the imatrix Q6 feels identical to Q8.
- **Links:** [Hugging Face](https://huggingface.co/inflatebot/MN-12B-Mag-Mell-R1)
- **Family** (as declared on Hugging Face): merged from [Fizzarolli/MN-12b-Sunrose](https://huggingface.co/Fizzarolli/MN-12b-Sunrose); merged from [IntervitensInc/Mistral-Nemo-Base-2407-chatml](https://huggingface.co/IntervitensInc/Mistral-Nemo-Base-2407-chatml); merged from [anthracite-org/magnum-v2.5-12b-kto](https://huggingface.co/anthracite-org/magnum-v2.5-12b-kto); merged from [elinas/Chronos-Gold-12B-1.0](https://huggingface.co/elinas/Chronos-Gold-12B-1.0); merged from [nbeerbower/mistral-nemo-bophades-12B](https://huggingface.co/nbeerbower/mistral-nemo-bophades-12B); merged from [nbeerbower/mistral-nemo-gutenberg-12B-v4](https://huggingface.co/nbeerbower/mistral-nemo-gutenberg-12B-v4); merged from [nbeerbower/mistral-nemo-wissenschaft-12B](https://huggingface.co/nbeerbower/mistral-nemo-wissenschaft-12B)
- **Discussion:** [1](https://huggingface.co/inflatebot/MN-12B-Mag-Mell-R1/discussions/19) · [2](https://huggingface.co/inflatebot/MN-12B-Mag-Mell-R1/discussions/20) · [3](https://huggingface.co/inflatebot/MN-12B-Mag-Mell-R1/discussions/14)
- **Popularity:** 260 Hugging Face likes · 3,630 recent downloads

### Muse-12B

**neural-model** · by LatitudeGames · 12B params · needs about 7.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** LatitudeGames' companion 12B for storytelling and roleplay, tagged text adventure and roleplay; ChatML format works.
- **Good at:** Easy-to-use creative companion at Q8 and moderate temperature.
- **Weak at:** Superseded in the author's own recommendations by newer models, per a user who moved on.
- **What people say:** A long-time user calls it the best 12B he knew, then says he now recommends Mag-Mell R1 or a Gemma 4 based merge instead.
- **Links:** [Hugging Face](https://huggingface.co/LatitudeGames/Muse-12B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [LatitudeGames/Muse-12B](https://huggingface.co/LatitudeGames/Muse-12B)
- **Discussion:** [1](https://huggingface.co/LatitudeGames/Muse-12B/discussions/2)
- **Popularity:** 30 Hugging Face likes · 4,341 recent downloads · licence on record: apache-2.0

### Qwen3-4B-RPG-Roleplay-V2

**neural-model** · by Chun121 (community) · 4B params · needs about 2.6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: MIT · released 2025-07 · maintained

- **What it does:** Roleplay and character-card fine-tune of Qwen3-4B-Base, trained with LoRA plus GRPO on the Gryphe Sonnet3.5-Charcard-Roleplay dataset; ships safetensors and GGUF.
- **Good at:** Character-card roleplay on very small hardware; the most downloaded roleplay-named model on the Hub by a wide margin.
- **Weak at:** Small size limits long-scene consistency; tagged NSFW/not-for-all-audiences, so unsuitable for work contexts.
- **Research note (no link, unverified):** Hub listing shows over 200K downloads against a few dozen likes, so it is mostly pulled by apps and quant pipelines rather than hand-picked.
- **Links:** [Hugging Face](https://huggingface.co/Chun121/Qwen3-4B-RPG-Roleplay-V2)
- **Family** (as declared on Hugging Face): adapter on [unsloth/Qwen3-4B-Base](https://huggingface.co/unsloth/Qwen3-4B-Base)
- **Popularity:** 94 Hugging Face likes · 22,276 recent downloads · licence on record: mit

### Rocinante-X-12B-v1

**neural-model** · by TheDrummer · 12B params · needs about 7.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: not stated on card; base Mistral-Nemo-Instruct-2407 is Apache-2.0 · released 2026-01 · active

- **What it does:** A Mistral-Nemo 12B roleplay and storytelling finetune from the Drummer line, whose stated aim is creativity and entertainment over correctness.
- **Good at:** Roleplay and storytelling flavour at 12B.
- **Weak at:** The author says intelligence and problem solving are not the priority.
- **What people say:** Users ask how it compares with the Rivermind-Lux 12B they use daily and plan to test it.
- **Links:** [Hugging Face](https://huggingface.co/TheDrummer/Rocinante-X-12B-v1-GGUF)
- **Family** (as declared on Hugging Face): quantized from [Mistral Nemo Instruct 2407](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#mistral-nemo-instruct-2407)
- **Discussion:** [1](https://huggingface.co/TheDrummer/Rocinante-X-12B-v1-GGUF/discussions/1)
- **Popularity:** 47 Hugging Face likes · 42,150 recent downloads

### SillyTavern

**tool-app** · by SillyTavern community · needs about <1 MB of memory (estimate) · runs on cpu, phone · licence: AGPL-3.0 · released 2023 · active

- **What it does:** The standard web frontend for character cards, lorebooks, group chats and instruct templates, talking to llama.cpp, KoboldCpp or any API.
- **Good at:** Managing characters and prompts; almost every roleplay model card quotes SillyTavern presets.
- **Weak at:** A power-user tool with a steep learning curve; wrong instruct templates are the top cause of broken output.
- **What people say:** Model-card threads regularly turn into SillyTavern template and preset questions (for example stop-token problems that turned out to be a mismatched ChatML template).
- **Links:** [Repo](https://github.com/SillyTavern/SillyTavern)
- **Discussion:** [1](https://huggingface.co/inflatebot/MN-12B-Mag-Mell-R1/discussions/14)
- **Popularity:** 36,337 GitHub stars · licence on record: AGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49717062) · [2](https://news.ycombinator.com/item?id=50730927)

### Wayfarer-2-12B

**neural-model** · by LatitudeGames (AI Dungeon) · 12B params · needs about 7.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-09 · maintained

- **What it does:** A text-adventure and roleplay model from the AI Dungeon team, trained so that player actions can fail and have consequences instead of the model always saying yes.
- **Good at:** Gritty, consequence-driven adventure play at a small size.
- **Weak at:** Not strong on complex multi-thread scenarios compared with much larger models.
- **What people say:** A user says it is far less capable than GLM 4.6 on complex scenarios but 'amazing' for its size, because actions can fail dramatically.
- **Links:** [Hugging Face](https://huggingface.co/LatitudeGames/Wayfarer-2-12B-GGUF)
- **Family** (as declared on Hugging Face): quantized from [LatitudeGames/Wayfarer-2-12B](https://huggingface.co/LatitudeGames/Wayfarer-2-12B)
- **Discussion:** [1](https://huggingface.co/LatitudeGames/Wayfarer-2-12B/discussions/2)
- **Popularity:** 31 Hugging Face likes · 4,241 recent downloads · licence on record: apache-2.0

### Darkest-muse-v1

**neural-model** · by sam-paech · 9B params · needs about 6.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: card says Apache-2.0 although the base is Gemma 2 (check Gemma terms) · released 2024-10 · stale

- **What it does:** A Gemma-2 9B creative-writing finetune trained with DPO on public-domain Gutenberg fiction (sci-fi, fantasy, romance, adventure); an abliterated community version exists.
- **Good at:** Darker, less assistant-like literary prose at 9B.
- **Weak at:** Old base with small context; no updates.
- **Research note (no link, unverified):** Mostly seen as a creative-writing leaderboard favourite from 2024.
- **Links:** [Hugging Face](https://huggingface.co/bartowski/Darkest-muse-v1-GGUF)
- **Family** (as declared on Hugging Face): quantized from [sam-paech/Darkest-muse-v1](https://huggingface.co/sam-paech/Darkest-muse-v1)
- **Popularity:** 13 Hugging Face likes · 786 recent downloads · licence on record: apache-2.0

### Gemma 3 27B-it QAT (Q4_0)

**neural-model** · by Google · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Gemma terms · released 2025-04 · superseded

- **What it does:** Quantisation-aware-trained 27B; the bartowski Q4_K_M GGUF is 16.5 GB.
- **Good at:** Fluent prose and multilingual writing; basis for many finetunes.
- **Weak at:** Replaced by Gemma 4 in 2026.
- **What people say:** One commenter likes it for README generation. In an MLX speed comparison on Apple silicon it ran noticeably slower than the other models listed.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-3-27b-it)
- **Family** (as declared on Hugging Face): fine-tuned from [google/gemma-3-27b-pt](https://huggingface.co/google/gemma-3-27b-pt); others here built on it: [Gemma 3 27B-it (Q4_K_M)](../long-tail-domains/subtitle-translation-and-matching.md#gemma-3-27b-it-q4_k_m)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45778011) · [2](https://news.ycombinator.com/item?id=45775449)
- **Popularity:** 2,081 Hugging Face likes · 194,874 recent downloads · licence on record: gemma

### magnum-v4-12b

**neural-model** · by anthracite-org · 12B params · needs about 7.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-11 · superseded

- **What it does:** A Mistral-Nemo finetune whose declared goal is to replicate the prose of Claude 3 Sonnet and Opus, trained on Claude-written instruction and writing data sets.
- **Good at:** Literary, fluent output for its era.
- **Weak at:** Aged base and no maintenance; training data is distilled from a closed model.
- **Research note (no link, unverified):** Appears as an ingredient in Mag-Mell's recipe and remains downloaded, but threads read were about newer models.
- **Links:** [Hugging Face](https://huggingface.co/anthracite-org/magnum-v4-12b-gguf)
- **Popularity:** 53 Hugging Face likes · 10,486 recent downloads · licence on record: apache-2.0

### magnum-v4-27b (Q4_K_M)

**neural-model** · by Anthracite · 27B params · needs about 18 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: Gemma terms · released 2024-10 · stale

- **What it does:** Gemma 2 27B fine-tune aimed at Claude-like prose; Q4_K_M GGUF is 16.6 GB.
- **Good at:** Roleplay and story writing.
- **Weak at:** Older base model.
- **What people say:** One thread praises the model for unusual characters and situations and says lowering the temperature helps.
- **Links:** [Hugging Face](https://huggingface.co/anthracite-org/magnum-v4-27b)
- **Discussion:** [1](https://huggingface.co/anthracite-org/magnum-v4-27b/discussions/1)
- **Popularity:** 21 Hugging Face likes · 214 recent downloads · licence on record: gemma

### Mistral-Nemo-12B-ArliAI-RPMax v1.2/v1.3

**neural-model** · by ArliAI · 12B params · needs about 7.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-12 · stale

- **What it does:** RPMax roleplay finetunes trained on deduplicated roleplay data, offered at 2B to 70B across several bases; the 12B Nemo versions were the popular ones.
- **Good at:** Varied character voices at 12B.
- **Weak at:** Superseded by newer Gemma 4 and Qwen3.5 tunes; no 2026 refresh at this size.
- **Research note (no link, unverified):** The card has a thread titled 'Incredible Model' and little else; practitioners now mention it mostly as history.
- **Links:** [Hugging Face](https://huggingface.co/ArliAI/Mistral-Nemo-12B-ArliAI-RPMax-v1.3-GGUF)
- **Popularity:** 16 Hugging Face likes · 1,698 recent downloads · licence on record: apache-2.0

### Peach-9B-8k-Roleplay and Peach-2.0-9B-8k-Roleplay

**neural-model** · by ClosedCharacter (community) · 9B params · needs about 5.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-08 · stale

- **What it does:** Chinese-and-English character roleplay 9B models with an 8K context, v2.0 released 2025-03; the two most-liked roleplay-named repos on the Hub.
- **Good at:** Persona-following chat in a single character card.
- **Weak at:** Only 8K context; superseded by Nemo-12B and Gemma-4 era roleplay tunes; low download counts.
- **Research note (no link, unverified):** Likes (about 125 and 100) far exceed downloads (a few hundred), which suggests enthusiast bookmarking more than active use.
- **Links:** [Hugging Face](https://huggingface.co/ClosedCharacter/Peach-2.0-9B-8k-Roleplay)
- **Popularity:** 100 Hugging Face likes · 357 recent downloads · licence on record: mit
- **When not to use it, from the project's page** (picked by a model, not rewritten): “Due to limitations in model parameters, the 9B model may perform poorly on mathematical tasks, coding tasks, and logical capabilities.” “Our training data is capped at a maximum length of 8k, so excessively long conversation turns may result in a decline in the quality of responses.” [source](https://huggingface.co/ClosedCharacter/Peach-2.0-9B-8k-Roleplay)

### Skyfall-36B-v2 (Q4_K_M)

**neural-model** · by TheDrummer · 36B params · needs about 24 GB of memory (estimate) · runs on nvidia, apple, amd, cpu · licence: other (see model card) · released 2025-02 · stale

- **What it does:** Upscaled Mistral Small 36B for roleplay; Q4_K_M GGUF is 22.4 GB.
- **Good at:** Long-form roleplay with more depth than 24B.
- **Weak at:** Heavy for 24 GB cards; older.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/TheDrummer/Skyfall-36B-v2)
- **Popularity:** 54 Hugging Face likes · 3,872 recent downloads · licence on record: other

## Where to watch

- huggingface.co/Gryphe
- huggingface.co/TheDrummer
- huggingface.co/LatitudeGames
- huggingface.co/SicariusSicariiStuff
- huggingface.co/mradermacher (GGUF quants of nearly every tune)
- r/SillyTavernAI
- r/LocalLLaMA
- r/KoboldAI
- TheDrummer BeaverAI Discord
- github.com/SillyTavern/SillyTavern releases
