# Next-edit prediction

*Family: [Mid-size single-job LLMs](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-02*

Predicts the next edit you are about to make from your recent changes, not just the cursor position, and suggests it as a jump-and-apply.

**Uses:** Tab-to-jump edit suggestions in editors; Repeated refactors across a file; Local replacement for paid Cursor-style tab models

## State of play

Open next-edit models went from one (Zed's Zeta, early 2025) to a real field in 2026: Sweep's 0.5B/1.5B/7B family and Zed's Zeta 2 and 2.1 on Seed-Coder-8B, all Apache-2.0 and runnable locally as GGUF. Plugins appeared within days for Neovim, VS Code, Emacs and Zed. People like the idea and the speed but are lukewarm on quality at 1.5B and ask for 7-20B models; training data is not released, which a Hacker News commenter called out. Cursor's and Copilot's own models are closed and out of scope here.

## What's still missing

No open next-edit model with a released training set; nothing between 1.5B and 7B from Sweep and no model tuned on non-Python/TypeScript stacks (a commenter called C# undertrained).

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [ast-grep](#ast-grep) | classical-method | ? | ? | cpu | MIT | active |
| [cursortab.nvim](#cursortabnvim) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [lfm3-1.7b-sweep-sft](#lfm3-17b-sweep-sft) | neural-model | 2.5 GB | ≤16 GB | cpu, nvidia, amd, apple | other (Liquid AI LFM licence base; see card) | active |
| [sweep-next-edit 0.5B](#sweep-next-edit-05b) | neural-model | 1 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [sweep-next-edit 1.5B](#sweep-next-edit-15b) | neural-model | 2 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [sweep-next-edit v2 7B](#sweep-next-edit-v2-7b) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [vscode-nes](#vscode-nes) | tool-app | ? | ? | cpu, nvidia, amd, apple | no licence stated | active |
| [Zed editor edit prediction](#zed-editor-edit-prediction) | tool-app | ? | ? | cpu, nvidia, amd, apple | mixed (GPL, AGPL and Apache parts; see repo) | active |
| [Zeta 2.1](#zeta-21) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Zeta (v1)](#zeta-v1) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | superseded |
| [Zeta 2](#zeta-2) | neural-model | 6 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | superseded |

## Entries

### ast-grep

**classical-method** · by community · memory need unknown · runs on cpu · licence: MIT · released 2022-07 · active

- **What it does:** Tree-sitter based structural search and rewrite tool: the deterministic way to apply a repeated edit across a codebase.
- **Good at:** Exact, auditable mass edits with no model at all.
- **Weak at:** You must write the pattern; it does not guess your next edit.
- **Research note (no link, unverified):** Included as the classical alternative for repetitive edits.
- **Links:** [Repo](https://github.com/ast-grep/ast-grep)
- **Popularity:** 16,833 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “Think of it as your old-friend grep, but matching AST nodes instead of text.” [source](https://github.com/ast-grep/ast-grep)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=50439541) · [2](https://news.ycombinator.com/item?id=50398673)

### cursortab.nvim

**tool-app** · by community (cursortab) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-06 · active

- **What it does:** Neovim plugin for edit completion that can use Sweep's next-edit model; its author integrated it on the day of the Sweep release.
- **Good at:** Brings a Cursor-style tab-to-jump workflow to Neovim with local models.
- **Weak at:** Neovim only.
- **What people say:** The plugin author posted in the Sweep Show HN thread that integration worked well.
- **Links:** [Repo](https://github.com/cursortab/cursortab.nvim)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46713106)
- **Popularity:** 269 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A Neovim plugin that provides edit completions and cursor predictions.” [source](https://github.com/cursortab/cursortab.nvim)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46717434) · [2](https://github.com/cursortab/cursortab.nvim/issues/11)

### lfm3-1.7b-sweep-sft

**neural-model** · by community (Walltim3) · 1.7B params · needs about 2.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: other (Liquid AI LFM licence base; see card) · released 2026-11 · active

- **What it does:** A community SFT of Liquid AI's LFM3-1.7B-Base for Sweep-style next-edit prompts.
- **Good at:** Shows the Sweep recipe being ported to a different small base.
- **Weak at:** Empty model card; unclear training data and no published quality evidence.
- **Research note (no link, unverified):** Notable only for several thousand downloads in its first weeks.
- **Links:** [Hugging Face](https://huggingface.co/Walltim3/lfm3-1.7b-sweep-sft)
- **Family** (as declared on Hugging Face): quantized from [LiquidAI/LFM3-1.7B-Base](https://huggingface.co/LiquidAI/LFM3-1.7B-Base)
- **Popularity:** 2 Hugging Face likes · 4,233 recent downloads · licence on record: other

### sweep-next-edit 0.5B

**neural-model** · by Sweep · 0.5B params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** The smaller sibling of the 1.5B model, also shipped as Q8_0 GGUF, for very constrained machines.
- **Good at:** Tiny and quick; runs almost anywhere.
- **Weak at:** Less accurate than 1.5B; same custom prompt format.
- **What people say:** Covered inside the same Show HN discussion.
- **Links:** [Hugging Face](https://huggingface.co/sweepai/sweep-next-edit-0.5B)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46713106)
- **Popularity:** 67 Hugging Face likes · 501 recent downloads · licence on record: apache-2.0

### sweep-next-edit 1.5B

**neural-model** · by Sweep · 1.5B params · needs about 2 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-01 · active

- **What it does:** Qwen2.5-Coder-based model that predicts your next edit: given the file, recent diffs and cursor, it rewrites the code block you are likely to change. Released as a Q8_0 GGUF with a run script.
- **Good at:** Fast local edit suggestions, sub-second on a laptop with speculative decoding according to the vendor; plugins exist for JetBrains, Neovim, VS Code and Emacs.
- **Weak at:** Quality is modest at 1.5B; 8K context; reported as over-eager on C#; needs its custom prompt format (<\|file_sep\|> blocks).
- **What people say:** The Show HN thread was very positive about running an open next-edit model locally, with Neovim and VS Code plugin authors integrating it the same day. Others said suggestions were good but not impressive for a 1.5B model and asked for a 10-20B version; one found ollama run did not work as documented and needed ollama pull hf.co/....
- **Links:** [Hugging Face](https://huggingface.co/sweepai/sweep-next-edit-1.5B) · [Home](https://blog.sweep.dev/posts/oss-next-edit)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46713106) · [2](https://huggingface.co/sweepai/sweep-next-edit-1.5B/discussions/3) · [3](https://huggingface.co/sweepai/sweep-next-edit-1.5B/discussions/1)
- **Popularity:** 342 Hugging Face likes · 1,670 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=46734093) · [2](https://news.ycombinator.com/item?id=46727261) · [3](https://news.ycombinator.com/item?id=46727096)

### sweep-next-edit v2 7B

**neural-model** · by Sweep · 7.6B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** Second-generation Sweep model on Qwen2.5-Coder-7B with a transformers inference script, a prefill strategy for the updated block and retrieval chunks from other files.
- **Good at:** Bigger context handling and better edits than the 1.5B; community GGUF (about 4.7 GB at Q4) and MLX/NVFP4 builds exist.
- **Weak at:** Needs a 6-8 GB GPU or an Apple laptop; the official card only documents the HF transformers path.
- **What people say:** Answers the Show HN request for a larger model; community quantizations appeared within days.
- **Links:** [Hugging Face](https://huggingface.co/sweepai/sweep-next-edit-v2-7B)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen2.5-Coder 7B (base)](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#qwen25-coder-7b-base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46713106)
- **Popularity:** 45 Hugging Face likes · 168 recent downloads · licence on record: apache-2.0

### vscode-nes

**tool-app** · by Sweep · memory need unknown · runs on cpu, nvidia, amd, apple · licence: no licence stated · released 2026-02 · active

- **What it does:** VS Code extension for Sweep next-edit suggestions.
- **Good at:** Official VS Code route for the Sweep models.
- **Weak at:** Very young; no licence file.
- **What people say:** Several Hacker News commenters asked how to try Sweep in VS Code and wrote their own rough extensions.
- **Links:** [Repo](https://github.com/sweepai/vscode-nes)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46713106)
- **Popularity:** 22 GitHub stars
- **Discussions that name it:** [1](https://github.com/sweepai/vscode-nes/issues/48) · [2](https://github.com/sweepai/vscode-nes/pull/36)

### Zed editor edit prediction

**tool-app** · by Zed Industries · memory need unknown · runs on cpu, nvidia, amd, apple · licence: mixed (GPL, AGPL and Apache parts; see repo) · released 2021-02 · active

- **What it does:** Open-source Rust editor with built-in edit prediction that can use Zeta models.
- **Good at:** First-class next-edit UX; open model and open dataset.
- **Weak at:** Default hosted prediction is a paid cloud service; local-model wiring was reported as restrictive.
- **What people say:** A commenter could not make LM Studio work as Zed's autocomplete provider because it was hard-wired to a few providers; another says it works well with the Sweep model.
- **Links:** [Repo](https://github.com/zed-industries/zed)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46713106)
- **Popularity:** 96,298 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43919549) · [2](https://news.ycombinator.com/item?id=44661758)

### Zeta 2.1

**neural-model** · by Zed Industries · 8.2B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-05 · active

- **What it does:** Current Zed edit-prediction model (model version 0323-multi-region-filtered-r3) from Seed-Coder-8B-Base. Takes related files, edit history and an editable region, and returns the rewritten region between marker tokens.
- **Good at:** Open weights from the editor maker, multi-region rewrites, third-party editor ports such as the zetacode VS Code extension.
- **Weak at:** Recommended inference settings are not documented; the one HF thread asking for them has no answer.
- **What people say:** The only community thread on HF is a user asking for recommended settings for GGUF/MLX use, unanswered at the time of reading. Zed users in the Sweep thread discuss pointing Zed at local models.
- **Links:** [Hugging Face](https://huggingface.co/zed-industries/zeta-2.1)
- **Family** (as declared on Hugging Face): fine-tuned from [Seed-Coder-8B-Base](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#seed-coder-8b-base)
- **Discussion:** [1](https://huggingface.co/zed-industries/zeta-2.1/discussions/1)
- **Popularity:** 145 Hugging Face likes · 1,194 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Zeta 2.1 is a code edit prediction (also known as next-edit suggestion) model finetuned from ByteDance-Seed/Seed-Coder-8B-Base.” [source](https://huggingface.co/zed-industries/zeta-2.1)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49483373)

### Zeta (v1)

**neural-model** · by Zed Industries · 7.6B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-01 · superseded

- **What it does:** First open edit-prediction model from Zed, a Qwen2.5-Coder-7B fine-tune trained on the open zeta dataset with SFT and DPO.
- **Good at:** Open dataset and recipe; the first widely used open next-edit model.
- **Weak at:** Replaced by Zeta 2 and 2.1; larger than Sweep's small models.
- **What people say:** Hacker News commenters note Zed already let people point edit prediction at custom models before Sweep's release.
- **Links:** [Hugging Face](https://huggingface.co/zed-industries/zeta)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46713106)
- **Popularity:** 423 Hugging Face likes · 520,359 recent downloads · licence on record: apache-2.0

### Zeta 2

**neural-model** · by Zed Industries · 8.2B params · needs about 6 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2026-03 · superseded

- **What it does:** Edit-prediction model fine-tuned from Seed-Coder-8B-Base with an SPM-style FIM prompt and numbered region markers. Bartowski GGUFs run it in llama.cpp (Q4_K_M about 5.2 GB).
- **Good at:** Handles multi-region edits in one pass.
- **Weak at:** Superseded by Zeta 2.1 two months later.
- **What people say:** Commenters describe Zeta 2 as a conservative autocomplete model that usually suggests only a few obvious lines. One who uses it finds it useful, while another thinks it is of limited value beyond reducing strain. One commenter calls it one of two very good autocomplete models, and another notes the open weights can be run locally.
- **Links:** [Hugging Face](https://huggingface.co/zed-industries/zeta-2)
- **Family** (as declared on Hugging Face): fine-tuned from [Seed-Coder-8B-Base](../mid-size-single-job-llms/fill-in-the-middle-code-completion.md#seed-coder-8b-base)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49109764) · [2](https://news.ycombinator.com/item?id=47866911) · [3](https://news.ycombinator.com/item?id=48077411)
- **Popularity:** 203 Hugging Face likes · 657 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Zeta 2 is a code edit prediction (also known as next-edit suggestion) model finetuned from ByteDance-Seed/Seed-Coder-8B-Base.” [source](https://huggingface.co/zed-industries/zeta-2)

## Where to watch

- sweepai and zed-industries on Hugging Face
- cursortab/cursortab.nvim and editor-plugin repos
- Hacker News Show HN posts
- r/LocalLLaMA
