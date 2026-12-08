# Shell-command risk classification

*Family: [Agents & safety](README.md) · 10 entries · maturity: early · researched 2026-12-02*

Decide whether a command a coding agent wants to run is safe, needs a human, or must be blocked, before it runs.

**Uses:** Approval pre-filter for Claude Code, Codex, Gemini CLI and similar agents; Auto-allow safe read-only commands to cut permission prompts; Block destructive git, filesystem, database and cloud commands; CI scan of scripts for footguns

## State of play

This is the thinnest category in the catalog. The big agent vendors use a closed classifier model for their 'auto' modes, so the open side is a mix of rule engines and a few tiny trained models. Rule engines such as Destructive Command Guard (a Rust hook with 50+ rule packs) and OpenAI Codex's prefix-rule policy engine are deterministic and fast but need constant false-positive fixes as shell syntax gets creative (heredocs, ssh pipelines, symlinks). Trained classifiers appeared only in late 2026: Interlock (a 16.9M-parameter ModernBERT classifier plus parser and policy, MIT), Cat Shell Risk Commander (a 3.7 MB TF-IDF linear model plus Cedar policies) and a 3B d1-based command-risk model. Their own cards warn about unseen-rule false positives, encoded payloads and single-command context. Shell parsers (mvdan/sh, tree-sitter-bash, bashlex) and ShellCheck supply the structure these tools need. A common hybrid is deterministic deny rules, allow-list fast paths and an LLM only for unknowns; the published one defaults to a cloud Haiku model, so it is out of scope here. Everyone agrees the classifier is a guardrail, not a sandbox.

## What's still missing

No independently validated open classifier for shell risk exists. Tiny classifiers (Interlock, Cat Shell Risk Commander) have only the authors' own tests, and there is no shared benchmark of real agent traffic. Vendor auto-mode classifiers are closed and cloud-hosted. Interlock is described in the wiki twice with conflicting licence data: its own page entry says MIT including embedded weights, while commenters on its Show HN asked to see the code and licence before installing a binary, and the page does not link a reviewable source repository. Treat Interlock as unreviewed until its source and licence are confirmed in a repository you can read; the open options with readable code are the rule engines and the Apache-2.0 or MIT classifiers listed here.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Cat Shell Risk Commander](#cat-shell-risk-commander) | classical-method | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Codex execpolicy (prefix-rule policy engine)](#codex-execpolicy-prefix-rule-policy-engine) | classical-method | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Community pre-execution guard hooks (agent-guard, schlock, command-guardian, spotter-sh)](#community-pre-execution-guard-hooks-agent-guard-schlock-command-guardian-spotter-sh) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT (agent-guard, command-guardian); WTFPL (schlock); MPL-2.0 (spotter-sh) | active |
| [d1-3B CLI command risk (v1, v1.5)](#d1-3b-cli-command-risk-v1-v15) | neural-model | 2.5 GB | ≤16 GB | nvidia, cpu, amd | LFM Open License v1.0 (commercial use only for entities under $10M annual revenue); dataset CC-BY-4.0 | active |
| [Destructive Command Guard (dcg)](#destructive-command-guard-dcg) | tool-app | 0.1 GB | ≤16 GB | cpu | MIT with an OpenAI/Anthropic rider (custom; GitHub reports NOASSERTION) | active |
| [Granite Guardian 4.1 8B (custom-criteria checks)](#granite-guardian-41-8b-custom-criteria-checks) | neural-model | 5 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Interlock](#interlock) | neural-model | 0.1 GB | ≤16 GB | cpu | MIT (including embedded weights) | active |
| [mvdan/sh (shfmt) and tree-sitter-bash](#mvdansh-shfmt-and-tree-sitter-bash) | library | 0.1 GB | ≤16 GB | cpu, browser | BSD-3-Clause (mvdan/sh); MIT (tree-sitter-bash) | active |
| [ShellCheck and bashlex](#shellcheck-and-bashlex) | classical-method | 0.1 GB | ≤16 GB | cpu | GPL-3.0 (both) | maintained |
| [gemma-3-4b-it-shell-risk (QLoRA adapter)](#gemma-3-4b-it-shell-risk-qlora-adapter) | neural-model | 3 GB | ≤16 GB | nvidia, cpu | Apache-2.0 (as stated on the card) | stale |

## Entries

### Cat Shell Risk Commander

**classical-method** · by patronus-studio · 3.7 MB TF-IDF + logistic regression params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Parses a command (POSIX shells, PowerShell, cmd) into structured facts, scores it with a linear TF-IDF model, and applies Cedar policies that can raise but never lower the decision, returning allow, ask or block with reasons. Python runtime or a Rust core at about 0.2 ms per command.
- **Good at:** Smallest and fastest option; transparent reasons; Cedar policies are auditable.
- **Weak at:** On commands with rules unseen in training the card reports roughly one in five benign commands flagged; base64 and PowerShell encoded payloads score at chance; archive exfiltration and padded commands are missed; one command at a time.
- **Research note (no link, unverified):** The card is unusually frank about false positives and warns that thresholds were tuned on the author's validation mix, so you must validate on your own agent traffic.
- **Links:** [Hugging Face](https://huggingface.co/patronus-studio/cat-shell-risk-commander)
- **Popularity:** 5 Hugging Face likes · 639 recent downloads · licence on record: apache-2.0

### Codex execpolicy (prefix-rule policy engine)

**classical-method** · by OpenAI (Codex CLI) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025 · active

- **What it does:** A policy engine in the open-source Codex CLI: Starlark prefix_rule entries match command tokens and return allow, prompt or forbidden with a justification, plus inline match/not_match examples validated at load time as unit tests, and host-executable path pinning.
- **Good at:** Readable, testable rules; part of a larger sandbox-approval-hook stack; can be reused outside Codex.
- **Weak at:** Prefix matching only in this release; hooks fire for shell calls but not for file-patch or most MCP calls.
- **What people say:** One user says Codex's permission policy system falls short of Claude Code's, and wrote a custom execpolicy rule to stop being asked to approve every test run.
- **Links:** [Repo](https://github.com/openai/codex)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45648487)
- **Popularity:** 137,152 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/openai/codex/issues/59060)

### Community pre-execution guard hooks (agent-guard, schlock, command-guardian, spotter-sh)

**tool-app** · by individual authors · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT (agent-guard, command-guardian); WTFPL (schlock); MPL-2.0 (spotter-sh) · released 2026-08 · active

- **What it does:** A long tail of small hooks that check Bash tool calls against deny patterns before an agent runs them; several parse commands with shfmt or tree-sitter.
- **Good at:** Drop-in single-file or single-binary protection against rm -rf, force pushes and similar.
- **Weak at:** Hobby maintenance; no shared test suite, so coverage and false-positive behaviour vary a lot.
- **What people say:** Posts such as 'Claude Code rm -rf'd my vault through a symlink' motivated many of them; none has a track record yet.
- **Links:** [Repo](https://github.com/vandith1/agent-guard) · [Home](https://github.com/27b-io/schlock)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47190721)
- **Popularity:** 3 GitHub stars · licence on record: MIT

### d1-3B CLI command risk (v1, v1.5)

**neural-model** · by yannelli (on Liquid AI d1-3B) · 3.1B params · needs about 2.5 GB of memory (estimate) · runs on nvidia, cpu, amd · licence: LFM Open License v1.0 (commercial use only for entities under $10M annual revenue); dataset CC-BY-4.0 · released 2026-10 · active

- **What it does:** A decision model that answers 19 typed questions about a command in one forward pass: five-level risk, 14 risk categories (data destruction, privilege escalation, shell footguns and so on), reversibility, root need and whether a human should review. GGUF builds exist.
- **Good at:** Rich, typed output rather than a single flag; trained on a public command-risk dataset.
- **Weak at:** Risk level is the weakest question and the middle 'low' level is poor; at the default cutoff it missed dozens of high/critical test commands; judges the command alone, not the machine; revenue-capped licence.
- **Research note (no link, unverified):** Very little community discussion; the card documents its limitations in detail.
- **Links:** [Hugging Face](https://huggingface.co/yannelli/d1-3b-cli-command-risk-v1.5)
- **Family** (as declared on Hugging Face): fine-tuned from [LiquidAI/d1-3B](https://huggingface.co/LiquidAI/d1-3B)
- **Popularity:** 31 recent downloads · licence on record: other

### Destructive Command Guard (dcg)

**tool-app** · by Jeffrey Emanuel (Dicklesworthstone) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT with an OpenAI/Anthropic rider (custom; GitHub reports NOASSERTION) · released 2026-01 · active

- **What it does:** A fast Rust pre-tool hook that blocks destructive shell, git and filesystem commands before agents run them; 50+ rule packs (databases, Kubernetes, Docker, cloud, Terraform), heredoc and inline-script scanning, a CI scan mode and an explain mode. Works with Claude Code, Codex, Gemini, Copilot and Cursor.
- **Good at:** Deterministic, millisecond, no model; broad coverage; very active (about 6k stars, daily commits).
- **Weak at:** Pattern rules chase shell syntax: open issues include false positives on quoted heredocs, ssh-fed scripts and rm flag variants; the licence rider is unusual and should be read before redistribution.
- **What people say:** The author's Show HN explains the design tension between speed on every tool call, false positives and coverage; the issue tracker is full of parsing edge cases.
- **Links:** [Repo](https://github.com/Dicklesworthstone/destructive_command_guard)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46835674) · [2](https://github.com/Dicklesworthstone/destructive_command_guard/issues)
- **Popularity:** 6,392 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47005598) · [2](https://news.ycombinator.com/item?id=46991544) · [3](https://github.com/Dicklesworthstone/destructive_command_guard/issues/407) · [4](https://github.com/Dicklesworthstone/destructive_command_guard/issues/125) · [5](https://github.com/Dicklesworthstone/destructive_command_guard/issues/520) · [6](https://github.com/Dicklesworthstone/destructive_command_guard/issues/461)

### Granite Guardian 4.1 8B (custom-criteria checks)

**neural-model** · by IBM · 8B params · needs about 5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-04 · active

- **What it does:** A guard model that judges prompts, responses or tool calls against a stated criterion with a yes/no score; includes function-calling-hallucination checks and bring-your-own criteria. It is not trained for shell risk, but can be pointed at one with a custom criterion.
- **Good at:** Permissive licence; GGUF builds; a ready tool-call checker.
- **Weak at:** English only; custom criteria need your own testing; 8B is heavy for per-command latency.
- **Research note (no link, unverified):** Seen as a general guard rather than a shell classifier; no practitioner reports found for shell use.
- **Links:** [Hugging Face](https://huggingface.co/ibm-granite/granite-guardian-4.1-8b)
- **Family** (as declared on Hugging Face): fine-tuned from [ibm-granite/granite-4.1-8b](https://huggingface.co/ibm-granite/granite-4.1-8b)
- **Popularity:** 52 Hugging Face likes · 9,601 recent downloads · licence on record: apache-2.0

### Interlock

**neural-model** · by Motor (gauss.motor.dev) · 16.9M (INT8 ModernBERT-based) params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT (including embedded weights) · released 2026-12 · active

- **What it does:** A single 22 MB Go binary that parses a shell command into an intermediate representation (expanding variables, paths, symlinks, scripts and common obfuscations), scores file, network and system danger with an embedded classifier fine-tuned from the 17M ettin encoder across 16 risk labels, then applies profile and allow/deny rules. 'interlock check' returns exit codes for safe, needs approval, denied.
- **Good at:** 8-16 ms checks on CPU, no GPU or Python; policy files and an audit log with redaction; designed for local-LLM harnesses.
- **Weak at:** Posted the day this research was done, so unproven; trained on synthetic data; the authors say static inspection and scoring can miss runtime changes and it is a guardrail, not a sandbox.
- **What people say:** Show HN (2026-12-02): commenters welcomed a real small embedded classifier after a stream of 'local 27B model as safety classifier' posts.
- **Links:** [Home](https://gauss.motor.dev/motor/interlock)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50730767)

### mvdan/sh (shfmt) and tree-sitter-bash

**library** · by Daniel Marti / tree-sitter · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: BSD-3-Clause (mvdan/sh); MIT (tree-sitter-bash) · released 2016 · active

- **What it does:** Real shell parsers. mvdan/sh parses bash, zsh and POSIX scripts into an AST (used by shfmt); tree-sitter-bash gives incremental concrete syntax trees. Tools use them to split pipes, chains and subshells so each part can be judged.
- **Good at:** Proper parsing instead of regex; widely used and maintained.
- **Weak at:** Parsing is not understanding: variable expansion, aliases and runtime effects are out of scope.
- **What people say:** Users have asked for zsh and mksh support and for configurable line-break style around &&, \|\| and pipes. A contributor has added initial set -x tracing to the interpreter.
- **Links:** [Repo](https://github.com/mvdan/sh) · [Home](https://github.com/tree-sitter/tree-sitter-bash)
- **Discussion:** [1](https://github.com/mvdan/sh/issues/120) · [2](https://github.com/mvdan/sh/issues/79) · [3](https://github.com/mvdan/sh/issues/21) · [4](https://github.com/mvdan/sh/pull/744)
- **Popularity:** 9,238 GitHub stars · licence on record: BSD-3-Clause

### ShellCheck and bashlex

**classical-method** · by Vidar Holen / Idan Kamara · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: GPL-3.0 (both) · released 2012 · maintained

- **What it does:** ShellCheck is the standard static analyser for shell scripts and flags classic footguns such as unquoted variables in rm -rf; bashlex is a Python bash parser (not updated since 2024).
- **Good at:** Catches accidental dangerous constructs in scripts an agent writes; zero model.
- **Weak at:** Finds bugs, not malice or intent; GPL licence matters for embedding; bashlex is stale.
- **What people say:** ShellCheck is the standard static checker for shell scripts and catches footguns such as unquoted variables. Some users report false positives on intentional word splitting and on SC2030/SC2031 in 0.7.2. Common requests are zsh support and recursive directory checking.
- **Links:** [Repo](https://github.com/koalaman/shellcheck) · [Home](https://github.com/idank/bashlex)
- **Discussion:** [1](https://news.ycombinator.com/item?id=10069293) · [2](https://github.com/koalaman/shellcheck/issues/380) · [3](https://github.com/koalaman/shellcheck/issues/2217) · [4](https://github.com/koalaman/shellcheck/issues/809) · [5](https://github.com/koalaman/shellcheck/issues/143)
- **Popularity:** 40,415 GitHub stars · licence on record: GPL-3.0
- **Discussions that name it:** [1](https://github.com/koalaman/shellcheck/issues/1369)

### gemma-3-4b-it-shell-risk (QLoRA adapter)

**neural-model** · by xprilion (community) · 4B (32.8M trainable) params · needs about 3 GB of memory (estimate) · runs on nvidia, cpu · licence: Apache-2.0 (as stated on the card) · released 2026-05 · stale

- **What it does:** A three-class (SAFE, RISKY, DANGEROUS) Linux command classifier fine-tuned from Gemma 3 4B IT on a tiny hand-augmented set.
- **Good at:** A worked example of fine-tuning a small LLM for shell risk.
- **Weak at:** Trained on 165 examples and tested on 21; flags 'sudo apt update' as risky; fooled by base64 and nesting; not a substitute for auditd, Falco or a sandbox.
- **Research note (no link, unverified):** A toy, honestly labelled as such by its author.
- **Links:** [Hugging Face](https://huggingface.co/xprilion/gemma-3-4b-it-shell-risk)
- **Family** (as declared on Hugging Face): adapter on [Gemma 3 (4B) as Karakeep text model](../how-people-use-them-app-level-categories/bookmark-and-note-auto-tagging.md#gemma-3-4b-as-karakeep-text-model)
- **Popularity:** 7 recent downloads · licence on record: apache-2.0

## Where to watch

- Show HN and r/ClaudeAI / r/LocalLLaMA posts on agent command guards
- Dicklesworthstone/destructive_command_guard issues
- openai/codex execpolicy changes
- Hugging Face text-classification search for 'command risk' and 'shell risk'
- huggingface datasets for command-risk (e.g. yannelli/cli-command-risk)
