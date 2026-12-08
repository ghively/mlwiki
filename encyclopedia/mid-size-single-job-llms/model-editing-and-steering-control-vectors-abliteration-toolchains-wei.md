# Model editing and steering (control vectors, abliteration toolchains, weight edits)

*Family: [Mid-size single-job LLMs](README.md) · 23 entries · maturity: moving-fast · researched 2026-12-02*

Methods that change a model's behaviour or stored facts without ordinary training, by adding vectors to activations, projecting a direction out of the weights, or directly editing weights.

**Uses:** Remove refusals (abliteration) or shift tone with a control vector at inference time; Correct a stored fact with ROME, MEMIT or AlphaEdit; Apply a writing-style control vector in llama.cpp; Probe and steer a small model with sparse-autoencoder features

## State of play

Abliteration went from a 2024 blog post and a TransformerLens notebook to a crowded toolchain: Heretic became the dominant tool (about 45k GitHub stars, thousands of derived models on Hugging Face) before its author archived it on 28 November 2026 with a farewell note; the community says it will continue in Discord and Matrix. Alternatives include llm-abliteration, abliterix, Apostate, ErisForge and publishers such as huihui-ai. Control vectors are older and quieter: llama.cpp can apply and generate them, repeng and jukofyork's tools exist, but the author of the biggest control-vector set says few new models suit them. Classic fact-editing (ROME, MEMIT, AlphaEdit via EasyEdit) works mostly on older models and reproductions are shaky. Most tools only suit models you can load in 16 GB with 4-bit loading, and the abliteration entries below are widely used to strip safeguards, which the tools' own READMEs flag.

## What's still missing

No standard, independent way to compare edit quality (published comparisons come from tool authors or a single reviewer), little tooling for models beyond dense decoders on 16 GB, and the maintained successor to Heretic is not settled.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AbliteratedOutTheBox (llama.cpp fork)](#abliteratedoutthebox-llamacpp-fork) | tool-app | 6 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Abliteration (refusal-direction ablation) method and mlabonne guide](#abliteration-refusal-direction-ablation-method-and-mlabonne-guide) | classical-method | 8 GB | ≤16 GB | nvidia, apple | n/a (method; guide is a blog post) | maintained |
| [abliterix](#abliterix) | library | 8 GB | ≤16 GB | nvidia | AGPL-3.0 | active |
| [Apostate](#apostate) | library | 8 GB | ≤16 GB | nvidia | MIT | active |
| [creative-writing-control-vectors (jukofyork)](#creative-writing-control-vectors-jukofyork) | neural-model | ? | ? | cpu, nvidia, apple | Apache-2.0 | maintained |
| [EasyEdit (knowledge editing and EasyEdit2 steering)](#easyedit-knowledge-editing-and-easyedit2-steering) | library | 8 GB | ≤16 GB | nvidia | MIT | maintained |
| [ErisForge](#erisforge) | library | 8 GB | ≤16 GB | nvidia | not stated | maintained |
| [Gemma Scope 2 and SAELens](#gemma-scope-2-and-saelens) | library | 2 GB | ≤16 GB | cpu, nvidia, apple | CC-BY-4.0 (SAE weights), MIT (SAELens) | active |
| [huihui-ai abliterated model releases](#huihui-ai-abliterated-model-releases) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, apple, amd | follows each base model | active |
| [llama.cpp control vectors (cvector-generator and --control-vector)](#llamacpp-control-vectors-cvector-generator-and---control-vector) | library | 4 GB | ≤16 GB | cpu, nvidia, apple, amd | MIT | maintained |
| [llm-abliteration (norm-preserving)](#llm-abliteration-norm-preserving) | library | 8 GB | ≤16 GB | nvidia, apple | GPL-3.0 | maintained |
| [mergekit](#mergekit) | library | 8 GB | ≤16 GB | cpu, nvidia, apple | LGPL-3.0 | maintained |
| [Persona Vectors](#persona-vectors) | library | 8 GB | ≤16 GB | nvidia | Apache-2.0 | maintained |
| [phantom-kv](#phantom-kv) | library | 6 GB | ≤16 GB | nvidia, apple | MIT | active |
| [pyreft and pyvene](#pyreft-and-pyvene) | library | 4 GB | ≤16 GB | nvidia, cpu | Apache-2.0 | maintained |
| [remove-refusals-with-transformers](#remove-refusals-with-transformers) | library | 8 GB | ≤16 GB | nvidia, apple | Apache-2.0 | maintained |
| [repeng](#repeng) | library | 8 GB | ≤16 GB | nvidia, cpu | MIT | maintained |
| [TransformerLens and nnsight](#transformerlens-and-nnsight) | library | 4 GB | ≤16 GB | nvidia, cpu, apple | MIT | active |
| [FailSpy abliterator](#failspy-abliterator) | library | 8 GB | ≤16 GB | nvidia | MIT | stale |
| [Heretic](#heretic) | library | 6 GB | ≤16 GB | nvidia | AGPL-3.0 | stale |
| [Representation Engineering (RepE) and CAA](#representation-engineering-repe-and-caa) | library | 8 GB | ≤16 GB | nvidia | MIT | stale |
| [ROME, MEMIT and AlphaEdit](#rome-memit-and-alphaedit) | classical-method | 8 GB | ≤16 GB | nvidia | MIT | stale |
| [steering-vectors and llm_steer-oobabooga](#steering-vectors-and-llm_steer-oobabooga) | library | 4 GB | ≤16 GB | nvidia, cpu | MIT | stale |

## Entries

### AbliteratedOutTheBox (llama.cpp fork)

**tool-app** · by heterodoxin · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2026-11 · active

- **What it does:** A llama.cpp fork whose llama-abliterate tool reduces refusals and disclaimers by editing activations at inference time, with weights untouched; needs no training or calibration corpus.
- **Good at:** No new weights file and works on GGUF.
- **Weak at:** Only for architectures exposing the shared control-vector hook.
- **What people say:** A GitHub issue reports that a rank-1 activation edit on a Gemma 4 26B-A4B QAT model on an M1 Pro Mac worked for the gate but produced evasive non-compliance instead of clean answers, so the approach did not carry over cleanly to MoE models.
- **Links:** [Repo](https://github.com/heterodoxin/AbliteratedOutTheBox)
- **Discussion:** [1](https://github.com/heterodoxin/AbliteratedOutTheBox/issues/1)
- **Popularity:** 240 GitHub stars · licence on record: MIT

### Abliteration (refusal-direction ablation) method and mlabonne guide

**classical-method** · by community (mlabonne, FailSpy and others) · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: n/a (method; guide is a blog post) · released 2024-06 · maintained

- **What it does:** Find the single direction in the residual stream that mediates refusal by contrasting harmful and harmless prompts, then project it out of the weights. The Hugging Face blog by mlabonne is the standard walkthrough.
- **Good at:** A cheap weight-level edit with no training and no inference cost.
- **Weak at:** The guide itself warns it degraded benchmark quality, which a follow-up DPO pass only partly recovered.
- **What people say:** A Hacker News thread of about 586 points debated ethics more than technique; the main practical caveat is from the author's own text.
- **Links:** [Paper](https://www.alignmentforum.org/posts/jGuXSZgv6qfdhMCuJ/refusal-in-llms-is-mediated-by-a-single-direction) · [Home](https://huggingface.co/blog/mlabonne/abliteration)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40665721)

### abliterix

**library** · by wuwangzhang1216 · needs about 8 GB of memory (estimate) · runs on nvidia · licence: AGPL-3.0 · released 2026-11 · active

- **What it does:** Uses Optuna search to pick abliteration parameters that trade off refusals against drift from the original model; ships 150+ configs for dense, MoE, SSM and vision-language models, with direct steering, LoRA and MoE-expert options and its own benchmark.
- **Good at:** Automatic tuning across many architectures.
- **Weak at:** Very new; the README states its own claims.
- **What people say:** One commenter reports that heretic and abliterix models they tried were worse than the originals, getting stuck in loops and falling apart in longer contexts of 8k tokens or more, even though short tests looked fine. A pull request fixes baseline restore idempotency, resource leaks and eval metrics.
- **Links:** [Repo](https://github.com/wuwangzhang1216/abliterix)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48535988) · [2](https://github.com/wuwangzhang1216/abliterix/pull/107)
- **Popularity:** 328 GitHub stars · licence on record: AGPL-3.0

### Apostate

**library** · by heterodoxin · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2026-05 · active

- **What it does:** A fast abliteration tool described as original work, tested mostly on Qwen2.5-7B.
- **Good at:** Quick runs with low drift on the tested model.
- **Weak at:** Narrow testing.
- **What people say:** A third-party comparison says all three tools tested worked, that Heretic did best, and that Apostate and the huihui models found almost unrelated refusal directions yet landed similarly.
- **Links:** [Repo](https://github.com/heterodoxin/apostate)
- **Discussion:** [1](https://huggingface.co/DreamFast/Qwen-2.5-7b-abliterlitics)
- **Popularity:** 52 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/heterodoxin/apostate/issues/4)

### creative-writing-control-vectors (jukofyork)

**neural-model** · by jukofyork (community) · vector files for 7B-123B models params · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-08 · maintained

- **What it does:** Ready-made llama.cpp control vectors for writing style (less flowery, more dialogue, more storytelling), with matching de-bias vectors that must be applied alongside.
- **Good at:** Style tweaks for creative writing without any fine-tuning; combinable.
- **Weak at:** Per-model files; the author says few new models suit this because releases are huge MoE or synthetic-data small models.
- **What people say:** Tester feedback in HF threads says the de-bias vectors alone are subtle and the dialogue vector is the most obvious; the author explained why new vectors have slowed.
- **Links:** [Hugging Face](https://huggingface.co/jukofyork/creative-writing-control-vectors-v3.0) · [Repo](https://github.com/jukofyork/control-vectors)
- **Discussion:** [1](https://huggingface.co/jukofyork/creative-writing-control-vectors-v3.0/discussions/1) · [2](https://huggingface.co/jukofyork/creative-writing-control-vectors-v3.0/discussions/16)
- **Popularity:** 50 GitHub stars · 66 Hugging Face likes · 42,276 recent downloads · licence on record: apache-2.0

### EasyEdit (knowledge editing and EasyEdit2 steering)

**library** · by Zhejiang University (zjunlp) · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-05 · maintained

- **What it does:** A unified framework for editing facts in LLMs (ROME, MEMIT, MEND and others) with benchmarks, plus EasyEdit2 for steering behaviour at inference time.
- **Good at:** One API to try many edit methods and evaluate them.
- **Weak at:** Reproducing published numbers has proved hard.
- **What people say:** A long GitHub thread documents someone failing to reproduce KnowEdit results with ROME and AdaLoRA, citing an unspecified generation config and metric-summary problems.
- **Links:** [Repo](https://github.com/zjunlp/EasyEdit) · [Home](https://zjunlp.github.io/project/KnowEdit)
- **Discussion:** [1](https://github.com/zjunlp/EasyEdit/issues/390)
- **Popularity:** 2,950 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/zjunlp/EasyEdit/issues/121) · [2](https://github.com/zjunlp/EasyEdit/issues/303) · [3](https://github.com/zjunlp/EasyEdit/issues/179) · [4](https://github.com/zjunlp/EasyEdit/issues/217)

### ErisForge

**library** · by Tsadoq · needs about 8 GB of memory (estimate) · runs on nvidia · licence: not stated · released 2024-10 · maintained

- **What it does:** A small Python library for abliterating LLMs in a few lines.
- **Good at:** Simplicity.
- **Weak at:** No licence stated; limited updates.
- **What people say:** The Show HN thread turned into a debate about censored DeepSeek behaviour in distilled versions rather than the tool itself.
- **Links:** [Repo](https://github.com/Tsadoq/ErisForge)
- **Discussion:** [1](https://news.ycombinator.com/item?id=42842123)
- **Popularity:** 292 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “ErisForge is a Python library designed to modify Large Language Models (LLMs) by applying transformations to their internal layers.” [source](https://github.com/Tsadoq/ErisForge)
- **Discussions that name it:** [1](https://github.com/Tsadoq/ErisForge/issues/9)

### Gemma Scope 2 and SAELens

**library** · by Google DeepMind / SAELens community · SAEs for 270M to 27B Gemma 3 models params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: CC-BY-4.0 (SAE weights), MIT (SAELens) · released 2025-12 · active

- **What it does:** Open sparse autoencoders for the Gemma 3 family and a library to train and use them; features can be read or amplified to steer behaviour of small Gemma models.
- **Good at:** Interpretable steering knobs on 270M to 4B models.
- **Weak at:** Only Gemma-family models; needs interpretability knowledge.
- **What people say:** Contributors are refactoring SAELens so SAE training is decoupled from the LLM activation store and evals, with per-architecture configs and activation caching moved to Hugging Face datasets. A fix saves the estimated norm scaling factor at checkpoint time.
- **Links:** [Hugging Face](https://huggingface.co/google/gemma-scope-2) · [Repo](https://github.com/decoderesearch/SAELens)
- **Discussion:** [1](https://github.com/decoderesearch/SAELens/pull/496) · [2](https://github.com/decoderesearch/SAELens/pull/468) · [3](https://github.com/decoderesearch/SAELens/pull/321) · [4](https://github.com/decoderesearch/SAELens/pull/395)
- **Popularity:** 1,598 GitHub stars · 97 Hugging Face likes · licence on record: cc-by-4.0
- **Discussions that name it:** [1](https://github.com/decoderesearch/SAELens/pull/425)

### huihui-ai abliterated model releases

**neural-model** · by huihui-ai (community) · varies (4B to 35B) params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: follows each base model · released 2025-02 · active

- **What it does:** A prolific Hugging Face publisher of already-abliterated checkpoints and GGUFs for many popular base models, so you can skip running the tool.
- **Good at:** Convenience: ready-to-run uncensored versions of new releases within days.
- **Weak at:** Quality varies per model and each carries the base licence and safety concerns.
- **What people say:** The control-vector author asked about huihui-ai in a thread and replied that abliteration helps little with some recent models.
- **Links:** [Hugging Face](https://huggingface.co/huihui-ai)
- **Discussion:** [1](https://huggingface.co/jukofyork/creative-writing-control-vectors-v3.0/discussions/16)

### llama.cpp control vectors (cvector-generator and --control-vector)

**library** · by llama.cpp community (vgel and contributors) · needs about 4 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: MIT · released 2024-03 · maintained

- **What it does:** llama.cpp can generate a control vector from paired prompts with PCA or mean and apply it with a scale and layer range at run time.
- **Good at:** Runs on CPU and any GGUF; no Python stack.
- **Weak at:** Per-model vectors only; the docs say it works better on layers above 10.
- **What people say:** In an HF thread the exllama users note the control-vector support needed forked tabbyAPI and exui builds and does not work with tensor parallel.
- **Links:** [Repo](https://github.com/ggml-org/llama.cpp)
- **Discussion:** [1](https://huggingface.co/jukofyork/creative-writing-control-vectors-v3.0/discussions/13)
- **Popularity:** 137,067 GitHub stars · licence on record: MIT

### llm-abliteration (norm-preserving)

**library** · by jim-plus (grimjim) · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: GPL-3.0 · released 2025-09 · maintained

- **What it does:** A Transformers-based abliteration tool with batch inference and support for dense and some MoE models, loading one shard on CPU and ablating one layer at a time on the GPU, 4-bit supported; tested on Llama-3.2, Qwen2.5-Coder, Ministral-8B, Mistral-7B, Gemma-3-27B and Mistral-Nemo.
- **Good at:** Low-VRAM abliteration of larger models.
- **Weak at:** README warns refusal is diffuse so removal is not guaranteed.
- **What people say:** Commenters describe it as a way to remove or weaken the refusal direction of a model on an ordinary desktop, and one suggests it can be baked into weights or applied at run time. A contributor added MPS support and says it was tested on a Mac Studio with gemma-3-12b. Another added cleanup so VRAM is released between measurement runs.
- **Links:** [Repo](https://github.com/jim-plus/llm-abliteration)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44909705) · [2](https://github.com/jim-plus/llm-abliteration/pull/7) · [3](https://github.com/jim-plus/llm-abliteration/pull/10)
- **Popularity:** 205 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49707058)

### mergekit

**library** · by Arcee AI · needs about 8 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: LGPL-3.0 · released 2023-08 · maintained

- **What it does:** Combines the weights of several models (linear, SLERP, task-arithmetic and other methods), a different kind of weight edit than abliteration; can run on CPU.
- **Good at:** Cheap way to blend skills or undo drift.
- **Weak at:** Outcomes depend heavily on the models merged.
- **What people say:** A commenter says mergekit merges in a hacky, heuristic way, and another calls a trainable alternative similar to mergekit. A GitHub issue proposes downscaling K and Q matrices for repeated layers in franken-merges.
- **Links:** [Repo](https://github.com/arcee-ai/mergekit)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39972073) · [2](https://news.ycombinator.com/item?id=39972018) · [3](https://github.com/arcee-ai/mergekit/issues/198)
- **Popularity:** 7,500 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=40065995) · [2](https://news.ycombinator.com/item?id=42896810) · [3](https://github.com/arcee-ai/mergekit/pull/682)

### Persona Vectors

**library** · by Safety Research (Anthropic Fellows) · needs about 8 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2025-07 · maintained

- **What it does:** Code to extract vectors for character traits (such as sycophancy), monitor them during fine-tuning and steer them at inference.
- **Good at:** Monitoring behaviour drift before a fine-tune is deployed.
- **Weak at:** Research code; tested on open Qwen and Llama models.
- **What people say:** Commenters cite Anthropic's persona vectors work as showing that character traits such as an evil trait can be monitored and pushed toward or away from during generation. One argues that context will sway a model's persona to some degree.
- **Links:** [Repo](https://github.com/safety-research/persona_vectors)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47053908) · [2](https://news.ycombinator.com/item?id=45785580) · [3](https://news.ycombinator.com/item?id=48291685)
- **Popularity:** 485 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50380690) · [2](https://news.ycombinator.com/item?id=47293501)

### phantom-kv

**library** · by lordx64 · needs about 6 GB of memory (estimate) · runs on nvidia, apple · licence: MIT · released 2026-09 · active

- **What it does:** Loads a small KV-cache graft that changes refusal behaviour without editing weights or using projection; the graft can be hot-swapped or unloaded to restore the original model.
- **Good at:** Fully reversible, megabytes not gigabytes.
- **Weak at:** Experimental.
- **Research note (no link, unverified):** No outside discussion read.
- **Links:** [Repo](https://github.com/lordx64/phantom-kv)
- **Popularity:** 284 GitHub stars · licence on record: MIT

### pyreft and pyvene

**library** · by Stanford NLP · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 · released 2024-02 · maintained

- **What it does:** Representation fine-tuning (ReFT) trains small interventions on hidden states instead of weights, and pyvene is the general library for intervening on PyTorch models.
- **Good at:** Tiny trainable edits with few parameters; documented with a TinyLlama demo.
- **Weak at:** Smaller user base than LoRA tooling.
- **What people say:** Users report pyreft issues: a reproduction of the GLUE CoLA result fell well short of the paper, bfloat16 failed, saving and reloading a ReftModel raised errors, and a recent update broke loading of trained models. Others hit dependency conflicts and could not reproduce the instruction-training recipe.
- **Links:** [Repo](https://github.com/stanfordnlp/pyreft)
- **Discussion:** [1](https://github.com/stanfordnlp/pyreft/issues/114) · [2](https://github.com/stanfordnlp/pyreft/issues/102) · [3](https://github.com/stanfordnlp/pyreft/issues/51) · [4](https://github.com/stanfordnlp/pyreft/issues/125) · [5](https://github.com/stanfordnlp/pyreft/issues/35) · [6](https://github.com/stanfordnlp/pyreft/issues/50)
- **Popularity:** 1,593 GitHub stars · licence on record: Apache-2.0

### remove-refusals-with-transformers

**library** · by Sumandora · needs about 8 GB of memory (estimate) · runs on nvidia, apple · licence: Apache-2.0 · released 2024-05 · maintained

- **What it does:** A compact refusal-removal implementation in pure Hugging Face Transformers, no TransformerLens.
- **Good at:** A short readable codebase many other tools borrowed from.
- **Weak at:** Single-purpose and minimal.
- **What people say:** Cited in a control-vector discussion as the source of a PCA-based abliteration script.
- **Links:** [Repo](https://github.com/Sumandora/remove-refusals-with-transformers)
- **Discussion:** [1](https://huggingface.co/jukofyork/creative-writing-control-vectors-v3.0/discussions/16)
- **Popularity:** 2,434 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/Sumandora/remove-refusals-with-transformers/issues/1) · [2](https://github.com/Sumandora/remove-refusals-with-transformers/issues/7)

### repeng

**library** · by vgel · needs about 8 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024-01 · maintained

- **What it does:** A Python library to train a RepE control vector in under a minute from contrastive prompts and attach it to a Hugging Face model.
- **Good at:** Fast experiments; export to GGUF for llama.cpp.
- **Weak at:** MPS back-end failures and Qwen3 incompatibilities reported.
- **What people say:** Hacker News commenters saw control vectors as a way to avoid keeping several fine-tuned copies; others replied LoRA adapters already solve that cheaply. GitHub issues report that training does not work on Apple MPS.
- **Links:** [Repo](https://github.com/vgel/repeng) · [Home](https://vgel.me/posts/representation-engineering/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39414532) · [2](https://github.com/vgel/repeng/issues/35)
- **Popularity:** 776 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=45208142)

### TransformerLens and nnsight

**library** · by TransformerLens community / NDIF · needs about 4 GB of memory (estimate) · runs on nvidia, cpu, apple · licence: MIT · released 2022-08 · active

- **What it does:** General interpretability libraries to cache, read and modify activations of local models; the substrate under most abliteration and steering notebooks.
- **Good at:** Direct access to activations for custom edits.
- **Weak at:** Supported-architecture lists lag new releases, which is why newer tools use plain Transformers.
- **What people say:** A user filed a bug report that Mixtral generated nonsense in TransformerLens. A researcher built HookedSAETransformer for their own work and found it useful enough to open-source. A pull request adds bloom-560m support with ALiBi positional embeddings.
- **Links:** [Repo](https://github.com/TransformerLensOrg/TransformerLens)
- **Discussion:** [1](https://github.com/TransformerLensOrg/TransformerLens/issues/570) · [2](https://github.com/TransformerLensOrg/TransformerLens/pull/536) · [3](https://github.com/TransformerLensOrg/TransformerLens/pull/434)
- **Popularity:** 4,122 GitHub stars · licence on record: MIT

### FailSpy abliterator

**library** · by FailSpy · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2024-05 · stale

- **What it does:** A Python library built on TransformerLens that ablates features such as refusal in supported models.
- **Good at:** Reference implementation others forked.
- **Weak at:** Last pushed June 2024; tied to TransformerLens-supported architectures.
- **What people say:** An open GitHub thread titled Towards Generalization collects links to the precursor papers and shows the community still discussing method choices there.
- **Links:** [Repo](https://github.com/FailSpy/abliterator)
- **Discussion:** [1](https://github.com/FailSpy/abliterator/issues/10)
- **Popularity:** 847 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/FailSpy/abliterator/issues/24) · [2](https://github.com/FailSpy/abliterator/issues/19) · [3](https://github.com/FailSpy/abliterator/pull/12)

### Heretic

**library** · by p-e-w (community, archived) · needs about 6 GB of memory (estimate) · runs on nvidia · licence: AGPL-3.0 · released 2025-09 · stale

- **What it does:** A training-free tool that edits a model to remove refusals by default, or with config files reduce slop, humour, sycophancy or verbosity; supports 4-bit loading via bitsandbytes and many dense, MoE and hybrid models. The repo was archived on 2026-11-28 with a farewell notice; a heretic-org on Hugging Face and forks exist.
- **Good at:** Zero-to-edited-model in one command on a gaming PC; widest model coverage and the most-used abliteration tool.
- **Weak at:** The original repo no longer takes changes; later forks and the community's own governance are still forming.
- **What people say:** An independent comparison on Qwen2.5-7B by a third party concluded Heretic was the most effective and least damaging of three abliteration tools.
- **Links:** [Repo](https://github.com/p-e-w/heretic) · [Home](https://heretic-project.org)
- **Discussion:** [1](https://github.com/p-e-w/heretic/issues/601) · [2](https://huggingface.co/DreamFast/Qwen-2.5-7b-abliterlitics)
- **Popularity:** 45,128 GitHub stars · licence on record: AGPL-3.0

### Representation Engineering (RepE) and CAA

**library** · by Center for AI Safety / nrimsky · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2023-09 · stale

- **What it does:** Research code for reading and steering concepts like honesty with activation vectors (RepE) and Contrastive Activation Addition (CAA) on Llama 2.
- **Good at:** The method source for most later steering tools.
- **Weak at:** Research code, last updated 2024.
- **What people say:** Mostly cited through repeng and the abliteration precursor threads.
- **Links:** [Repo](https://github.com/andyzoujm/representation-engineering)
- **Discussion:** [1](https://github.com/FailSpy/abliterator/issues/10)
- **Popularity:** 1,060 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “RepE places population-level representations, rather than neurons or circuits, at the center of analysis, equipping us with novel methods for monitoring and manipulating high-level cognitive phenomena in deep neural networks (DNNs).” [source](https://github.com/andyzoujm/representation-engineering)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=42563111) · [2](https://github.com/andyzoujm/representation-engineering/issues/16) · [3](https://github.com/andyzoujm/representation-engineering/issues/28) · [4](https://github.com/andyzoujm/representation-engineering/issues/18) · [5](https://github.com/andyzoujm/representation-engineering/issues/14) · [6](https://github.com/andyzoujm/representation-engineering/issues/10)

### ROME, MEMIT and AlphaEdit

**classical-method** · by Bau Lab / USTC and collaborators · needs about 8 GB of memory (estimate) · runs on nvidia · licence: MIT · released 2022-02 · stale

- **What it does:** Locate-and-edit fact injection methods: ROME edits one fact in a mid-layer MLP, MEMIT scales to thousands, AlphaEdit constrains edits to a null space to protect old knowledge.
- **Good at:** Changing a specific stored fact with no training run.
- **Weak at:** Mostly validated on GPT-J, Llama-2 and Llama-3-8B; open issues about GPU memory, missing model support and threshold sensitivity.
- **What people say:** AlphaEdit issues cover CUDA out-of-memory and Qwen usage; ROME and MEMIT have unresolved GPT-J and multi-GPU issues.
- **Links:** [Repo](https://github.com/kmeng01/memit)
- **Discussion:** [1](https://github.com/jianghoucheng/AlphaEdit/issues/3)
- **Popularity:** 571 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/kmeng01/memit/issues/21) · [2](https://github.com/kmeng01/memit/issues/12) · [3](https://github.com/kmeng01/memit/issues/11) · [4](https://github.com/kmeng01/memit/issues/3)

### steering-vectors and llm_steer-oobabooga

**library** · by David Chanin / Hellisotherpeople · needs about 4 GB of memory (estimate) · runs on nvidia, cpu · licence: MIT · released 2024-01 · stale

- **What it does:** A PyTorch/Hugging Face steering-vector library, and a text-generation-webui extension that adds steering vectors to a local chat UI.
- **Good at:** GUI-friendly steering for tinkerers.
- **Weak at:** Both were last pushed in 2024 and 2025.
- **What people say:** Shared on Hacker News in March 2024; no ongoing community.
- **Links:** [Repo](https://github.com/steering-vectors/steering-vectors)
- **Discussion:** [1](https://news.ycombinator.com/item?id=39832062)
- **Popularity:** 168 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/steering-vectors/steering-vectors/pull/18) · [2](https://github.com/steering-vectors/steering-vectors/pull/53)

## Where to watch

- github.com/p-e-w/heretic and its Discord, Matrix and the heretic-org on Hugging Face
- r/LocalLLaMA for new abliteration and control-vector tools
- github.com/zjunlp/EasyEdit, github.com/vgel/repeng
- huggingface.co/huihui-ai and huggingface.co/DreamFast (comparison write-ups)
- Alignment Forum posts on refusal directions
