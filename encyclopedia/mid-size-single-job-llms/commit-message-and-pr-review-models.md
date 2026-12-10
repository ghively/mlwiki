# Commit message and PR review models

*Family: [Mid-size single-job LLMs](README.md) · 17 entries · maturity: early · researched 2026-12-02*

Writes commit messages and pull-request descriptions from a diff, and reviews changes by flagging problems or drafting review comments.

**Uses:** Commit-message hooks; PR summaries and automated first-pass review; Commit-quality filtering

## State of play

There is no widely recognised small specialist model for this job. The common setup is a CLI (opencommit, aicommits, aicommit2, lumen) or a PR action pointed at a general 7-9B local model through Ollama or LM Studio. Dedicated models are tiny hobby or research fine-tunes: Distil Labs' 0.6B TypeScript commit bot, a few Qwen and Gemma commit-message tunes, JetBrains Research and Microsoft's 2022-23 CodeT5-style baselines, and one classifier-style reviewer that outputs probabilities. User reports are consistent: local models work for short diffs, but context limits and wrong-diff messages hurt, and some users still found hosted GPT-3.5 better. Rule-based tools (commitlint, git-cliff, Semgrep, reviewdog) remain the dependable baseline. A 32B code-review fine-tune exists but does not fit 16 GB.

## What's still missing

No actively maintained open small model trained on real review comments, no evaluation people trust, and no open model for PR-description generation; the one code-review fine-tune found (Qwen2.5-Coder-32B) is too large.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [aicommit2](#aicommit2) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [aicommits](#aicommits) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [commit-message-quality-codebert](#commit-message-quality-codebert) | neural-model | 0.3 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | maintained |
| [commitlint, Commitizen and git-cliff](#commitlint-commitizen-and-git-cliff) | classical-method | ? | ? | cpu | MIT (commitlint, Commitizen) / Apache-2.0 (git-cliff) | active |
| [d1-3B Code Review Decisions](#d1-3b-code-review-decisions) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | other (Liquid AI d1 licence; read terms) | active |
| [distil-commit-bot TS (Qwen3-0.6B)](#distil-commit-bot-ts-qwen3-06b) | neural-model | 0.8 GB | ≤16 GB | cpu, nvidia, amd, apple, phone | Apache-2.0 | active |
| [git-commit-3B](#git-commit-3b) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | qwen-research (non-commercial research licence) | active |
| [git-commit-message-splitter (Qwen3 4B / 14B)](#git-commit-message-splitter-qwen3-4b--14b) | neural-model | 3 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [git-diff-to-commit (Gemma 3 270M)](#git-diff-to-commit-gemma-3-270m) | neural-model | 0.6 GB | ≤16 GB | apple, cpu | Gemma terms of use | active |
| [lumen](#lumen) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Ollama PR-review GitHub Actions (gitfox, ollama-pr-review-action)](#ollama-pr-review-github-actions-gitfox-ollama-pr-review-action) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT / not stated | active |
| [opencommit (oco)](#opencommit-oco) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [PR-Agent](#pr-agent) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Semgrep and reviewdog](#semgrep-and-reviewdog) | classical-method | ? | ? | cpu | LGPL-2.1 (Semgrep) / MIT (reviewdog) | active |
| [CodeReviewer](#codereviewer) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |
| [git-commit-message (reasoning version)](#git-commit-message-reasoning-version) | neural-model | 3.9 GB | ≤16 GB | cpu, nvidia, amd, apple | not stated on card | stale |
| [JetBrains CMG CodeReviewer models](#jetbrains-cmg-codereviewer-models) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 | stale |

## Entries

### aicommit2

**tool-app** · by community (tak-bro) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024 · active

- **What it does:** Reactive CLI that asks several providers at once, including Ollama, for commit messages; also handles Jujutsu and YADM.
- **Good at:** Fan-out to local and cloud models for comparison.
- **Weak at:** Quality still depends on the model you choose.
- **What people say:** One commenter says aicommit2 works great and installs easily through npm, and plans to compare it with another commit-message tool.
- **Links:** [Repo](https://github.com/tak-bro/aicommit2)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45724850)
- **Popularity:** 530 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/tak-bro/aicommit2/issues/90)

### aicommits

**tool-app** · by Nutlope · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023 · active

- **What it does:** CLI that generates commit messages; now supports Ollama, LM Studio and any OpenAI-compatible endpoint.
- **Good at:** Simple and widely used (about 9k stars).
- **Weak at:** Small local context windows limit large diffs.
- **What people say:** A feature thread asked for Ollama; users made it work through LM Studio and noted that most local models have short context (about 32k at best) so big diffs fail, and one said GPT-3.5 still worked a lot better than the local LLM.
- **Links:** [Repo](https://github.com/Nutlope/aicommits)
- **Discussion:** [1](https://github.com/Nutlope/aicommits/issues/256)
- **Popularity:** 9,131 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/Nutlope/aicommits/issues/136) · [2](https://github.com/Nutlope/aicommits/pull/177) · [3](https://github.com/Nutlope/aicommits/pull/163) · [4](https://github.com/Nutlope/aicommits/pull/194) · [5](https://github.com/Nutlope/aicommits/pull/69)

### commit-message-quality-codebert

**neural-model** · by community (saridormi) · 0.12B params · needs about 0.3 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2024-02 · maintained

- **What it does:** CodeBERT-based classifier that rates the quality of commit messages, useful for filtering training data or linting messages.
- **Good at:** Tiny and fast; a rare quality judge for commit messages.
- **Weak at:** Classifier only; does not generate text.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/saridormi/commit-message-quality-codebert)
- **Popularity:** 2 Hugging Face likes · 61 recent downloads · licence on record: apache-2.0

### commitlint, Commitizen and git-cliff

**classical-method** · by community · memory need unknown · runs on cpu · licence: MIT (commitlint, Commitizen) / Apache-2.0 (git-cliff) · released 2016 · active

- **What it does:** Rule-based tooling for the conventional-commit convention: lint messages, guide authors with prompts, and build changelogs from commit history.
- **Good at:** Deterministic, instant and free; the standard baseline any model must beat.
- **Weak at:** Cannot write messages from a diff.
- **Research note (no link, unverified):** The biggest repos here have about 19k (commitlint) and 12k (git-cliff) stars.
- **Links:** [Repo](https://github.com/conventional-changelog/commitlint)
- **Popularity:** 18,855 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/conventional-changelog/commitlint/issues/613) · [2](https://github.com/conventional-changelog/commitlint/pull/4629) · [3](https://github.com/conventional-changelog/commitlint/pull/3850)

### d1-3B Code Review Decisions

**neural-model** · by community (yannelli) · 3.1B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: other (Liquid AI d1 licence; read terms) · released 2026-10 · active

- **What it does:** Liquid AI d1-3B tuned for JavaScript and TypeScript review. It reads a snippet and the task once and outputs probabilities for 13 typed questions: which of 10 review flaws are present, whether any flaw exists, the most important one and mergeability. Does not generate text.
- **Good at:** A different design: fast structured verdicts instead of free-text comments.
- **Weak at:** JS/TS only; trained on a synthetic dataset; no free-text review.
- **Research note (no link, unverified):** Few downloads.
- **Links:** [Hugging Face](https://huggingface.co/yannelli/d1-3b-code-review-decisions)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/d1-3B](https://huggingface.co/LiquidAI/d1-3B)
- **Popularity:** 2 Hugging Face likes · 38 recent downloads · licence on record: other

### distil-commit-bot TS (Qwen3-0.6B)

**neural-model** · by Distil Labs · 0.6B params · needs about 0.8 GB of memory (estimate) · runs on cpu, nvidia, amd, apple, phone · licence: Apache-2.0 · released 2025-11 · active

- **What it does:** A 0.6B model distilled to write commit messages for TypeScript repositories, run locally with Ollama and a small watcher script.
- **Good at:** Tiny and private; designed to watch a repo and propose messages.
- **Weak at:** TypeScript only; small context; distilled from larger models.
- **Research note (no link, unverified):** Low download counts.
- **Links:** [Hugging Face](https://huggingface.co/distil-labs/distil-commit-bot-ts-Qwen3-0.6B)
- **Family** (as declared on Hugging Face): quantized from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Popularity:** 3 Hugging Face likes · 91 recent downloads · licence on record: apache-2.0

### git-commit-3B

**neural-model** · by community (CyrusCheungkf) · 3.1B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: qwen-research (non-commercial research licence) · released 2025-04 · active

- **What it does:** Qwen2.5-Coder-3B-Instruct fine-tuned on the CommitBench dataset to write commit messages from diffs, with a long system prompt about describing why and how.
- **Good at:** Uses a public benchmark dataset so results can be reproduced.
- **Weak at:** Non-commercial licence; no independent evaluation.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/CyrusCheungkf/git-commit-3B)
- **Family** (as declared on Hugging Face): quantized from [Qwen/Qwen2.5-Coder-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct)
- **Popularity:** 3 Hugging Face likes · 157 recent downloads

### git-commit-message-splitter (Qwen3 4B / 14B)

**neural-model** · by Tavernari · 4B / 14B params · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-08 · active

- **What it does:** Unsloth fine-tunes of Qwen3-4B-Instruct-2507 and Qwen3-14B that, per their name, split changes into separate commits; community GGUFs exist.
- **Good at:** Small enough for any laptop at 4B.
- **Weak at:** Model cards are only Unsloth boilerplate, so the exact task format is undocumented.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/Tavernari/git-commit-message-splitter-Qwen3-4B)
- **Popularity:** 2 Hugging Face likes · 17 recent downloads · licence on record: apache-2.0

### git-diff-to-commit (Gemma 3 270M)

**neural-model** · by community (hks350d) · 0.27B params · needs about 0.6 GB of memory (estimate) · runs on apple, cpu · licence: Gemma terms of use · released 2025-08 · active

- **What it does:** Gemma-3-270M-it LoRA tuned with MLX on macOS to turn a unified git diff into a short English commit message.
- **Good at:** Extremely small and fast on Apple silicon.
- **Weak at:** Diffs are truncated to about 3,000 characters and a 2,048-token window; English only.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/hks350d/git-diff-to-commit-gemma-3-270m)
- **Family** (as declared on Hugging Face): quantized from [Gemma 3 270M and T5Gemma 2](../documents-text/summarization.md#gemma-3-270m-and-t5gemma-2)
- **Popularity:** 1 Hugging Face likes · 25 recent downloads · licence on record: gemma

### lumen

**tool-app** · by community (jnsahaj) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024 · active

- **What it does:** CLI with diff viewer, AI commit messages and change summaries; Ollama is a supported local provider.
- **Good at:** Combines review reading with message generation.
- **Weak at:** Defaults to a general model (llama3.2 per README) not a specialist.
- **Links:** [Repo](https://github.com/jnsahaj/lumen)
- **Popularity:** 2,932 GitHub stars · licence on record: MIT
- **How it works, from the project's page** (picked by a model, not rewritten): “A fast terminal diff viewer and code review TUI, written in Rust.” [source](https://github.com/jnsahaj/lumen)
- **Discussions that name it:** [1](https://github.com/jnsahaj/lumen/pull/58) · [2](https://github.com/jnsahaj/lumen/pull/108)

### Ollama PR-review GitHub Actions (gitfox, ollama-pr-review-action)

**tool-app** · by community · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT / not stated · released 2026 · active

- **What it does:** Small GitHub Actions that run a review of a pull request through a local Ollama model on a self-hosted runner.
- **Good at:** No API keys or cloud dependency.
- **Weak at:** Tiny projects with few stars; quality depends on the local model.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/xCaptaiN09/gitfox)
- **Popularity:** 1 GitHub stars · licence on record: MIT

### opencommit (oco)

**tool-app** · by community (di-sukharev) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023 · active

- **What it does:** CLI that writes commit messages from the staged diff; supports local models through Ollama as well as cloud APIs.
- **Good at:** Popular (about 7.5k stars), conventional-commit support, easy local setup.
- **Weak at:** Issue reports show the model sometimes writes a message unrelated to the diff, and prompt bugs affected a lot of messages.
- **What people say:** Issue #252: users saw commit messages about files that were not in the diff, one tracing it to the translation file being used as inspiration. Issue #66 collects rate-limit errors from cloud use.
- **Links:** [Repo](https://github.com/di-sukharev/opencommit)
- **Discussion:** [1](https://github.com/di-sukharev/opencommit/issues/252) · [2](https://github.com/di-sukharev/opencommit/issues/66)
- **Popularity:** 7,554 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/di-sukharev/opencommit/issues/89) · [2](https://github.com/di-sukharev/opencommit/pull/269)

### PR-Agent

**tool-app** · by PR-Agent project (originated at Qodo) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-07 · active

- **What it does:** Open-source pull-request reviewer, describer and improver that runs as a GitHub Action, CLI or app and can be pointed at different model back ends.
- **Good at:** Mature PR workflow (describe, review, improve) with active development.
- **Weak at:** Prompts are written for strong hosted models; local small models may be weak at long diffs.
- **Research note (no link, unverified):** Recent pull requests focus on adding hosted model support and credential isolation, not on small local models.
- **Links:** [Repo](https://github.com/The-PR-Agent/pr-agent)
- **Popularity:** 16,837 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/The-PR-Agent/pr-agent/pull/809) · [2](https://github.com/The-PR-Agent/pr-agent/pull/3389)

### Semgrep and reviewdog

**classical-method** · by community · memory need unknown · runs on cpu · licence: LGPL-2.1 (Semgrep) / MIT (reviewdog) · released 2016 · active

- **What it does:** Static-analysis rule engine (Semgrep) and a bridge (reviewdog) that posts linter output as PR review comments: the non-neural code-review stack.
- **Good at:** Reproducible findings with no model; reviewdog works with any linter.
- **Weak at:** Only finds what rules describe; no judgment on design or intent.
- **Links:** [Repo](https://github.com/semgrep/semgrep)
- **Popularity:** 18,166 GitHub stars · licence on record: LGPL-2.1
- **How it works, from the project's page** (picked by a model, not rewritten): “Semgrep is a fast, open-source, static analysis tool that searches code, finds bugs, and enforces secure guardrails and coding standards.” [source](https://github.com/semgrep/semgrep)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=32649230)

### CodeReviewer

**neural-model** · by Microsoft Research · 0.2B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2022-07 · stale

- **What it does:** T5-style model pre-trained on code changes and review comments for review tasks: estimating whether a change needs comments, generating a review comment, and refining code.
- **Good at:** Task-specific and tiny; the standard academic code-review baseline.
- **Weak at:** A 2022 design; comments tend to be generic compared with instruction-tuned coders.
- **Research note (no link, unverified):** Still the most-liked code-review model on HF but rarely discussed as a practical tool.
- **Links:** [Hugging Face](https://huggingface.co/microsoft/codereviewer) · [Paper](https://arxiv.org/abs/2203.09095)
- **Popularity:** 141 Hugging Face likes · 685 recent downloads · licence on record: apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “CodeReviewer is a model pre-trained with code change and code review data to support code review tasks.” [source](https://huggingface.co/microsoft/codereviewer)

### git-commit-message (reasoning version)

**neural-model** · by Tavernari · unknown params · needs about 3.9 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: not stated on card · released 2024-04 · stale

- **What it does:** Turns a diff into a commit message and shows its reasoning first. Beta; also published through the Ollama library.
- **Good at:** Explains why it chose a message, in a fixed structured format.
- **Weak at:** Beta, unclear size and licence on the card.
- **Research note (no link, unverified):** Dozens of likes on HF.
- **Links:** [Hugging Face](https://huggingface.co/Tavernari/git-commit-message)
- **Popularity:** 26 Hugging Face likes · 975 recent downloads

### JetBrains CMG CodeReviewer models

**neural-model** · by JetBrains Research · 0.2B params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 · released 2023-08 · stale

- **What it does:** Research commit-message-generation models built on CodeReviewer, with and without commit history, from JetBrains Research's work on commit message generation.
- **Good at:** Compact research baselines with a documented method.
- **Weak at:** Quality well behind current small LLMs; older training data.
- **Research note (no link, unverified):** A few HF likes.
- **Links:** [Hugging Face](https://huggingface.co/JetBrains-Research/cmg-codereviewer-with-history)
- **Popularity:** 3 Hugging Face likes · 120 recent downloads · licence on record: apache-2.0

## Where to watch

- JetBrains Research and Microsoft CodeBERT repos
- Distil Labs on Hugging Face
- CommitBench dataset and Maxscha work
- opencommit, aicommits and PR-Agent issue trackers
- r/LocalLLaMA
