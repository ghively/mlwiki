# Agent defence frameworks

*Family: [Agents & safety](README.md) · 22 entries · maturity: early · researched 2026-12-02*

Limit what an agent can do when it reads untrusted text, by design (control and data separation, privilege rules, information-flow tracking, sandboxes and approval gates) rather than only trying to detect malicious prompts.

**Uses:** Safer email, browser and coding agents that read untrusted content; Policy checks on every tool call; Audit and review of agent trajectories; Sandboxing agent processes and networks

## State of play

The research consensus in 2025-26 is that detecting injections with a model is not enough, so effort has shifted to out-of-band enforcement. CaMeL (Google DeepMind) splits a privileged planner from a quarantined reader and tracks data flow in a custom interpreter; FIDES (Microsoft) labels data with integrity levels; Progent restricts which tools may be called with which arguments; AgentSpec and Invariant Guardrails give rule languages for tool calls. Most are research code or early libraries, and a 2026 paper (AgentDyn) argues existing defences are still far from real-world deployment because they either miss attacks or block legitimate work. On the model side, Meta SecAlign (8B, 70B) trains the model itself to resist injections, LlamaFirewall bundles PromptGuard, AlignmentCheck and CodeShield, and new small trajectory guards (AgentDoG 0.8B-4B, ShieldAgent 7B) judge whole agent runs. Practical hardening today is mostly sandboxes and approval hooks (Anthropic's sandbox-runtime, bubblewrap, Codex's sandbox/approval stack) plus allow-lists. Practitioners stress that these reduce but do not remove risk, and that any defence needs adaptive attack testing (AgentDojo). A crop of sub-150M prompt-injection classifiers (ProtectAI DeBERTa, NeuralTrust, bert-tiny and others) now covers the cheap first-stage filter role, while Qwen3Guard and gpt-oss-safeguard cover policy-style moderation; community reviews note small encoders miss non-English and mid-text injections and over-flag security documentation.

## What's still missing

No by-design defence (CaMeL, FIDES, Progent) is packaged and supported for production use with small local models; most need a strong planner LLM and are research code. Trajectory-guard models under 8B are only weeks old with no independent evaluation.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AgentDoG (Jev, Jev-FG: Qwen3.5 0.8B, 2B, 4B; Llama-3.1 8B)](#agentdog-jev-jev-fg-qwen35-08b-2b-4b-llama-31-8b) | neural-model | 2 GB | ≤16 GB | nvidia, amd, apple | Apache-2.0 (Qwen3.5 versions); Llama 3.1 licence (8B) | active |
| [AgentDojo](#agentdojo) | tool-app | ? | ? | cpu | MIT | maintained |
| [AgentSpec](#agentspec) | library | ? | ? | cpu | not stated in the repository | maintained |
| [Anthropic sandbox-runtime, bubblewrap and firejail](#anthropic-sandbox-runtime-bubblewrap-and-firejail) | tool-app | 0.1 GB | ≤16 GB | cpu | Apache-2.0 (sandbox-runtime); LGPL-2.0-or-later for bubblewrap (GitHub reports NOASSERTION; verify); GPL-2.0 (firejail) | active |
| [bert-tiny-injection-detector](#bert-tiny-injection-detector) | neural-model | 50 MB | ≤16 GB | cpu, browser, mcu | Apache-2.0 | active |
| [electra-small-prompt-injection-v1](#electra-small-prompt-injection-v1) | neural-model | 0.1 GB | ≤16 GB | cpu, browser | unknown (check card) | active |
| [Galvanize-3](#galvanize-3) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia | Apache-2.0 | active |
| [gpt-oss-safeguard-20b](#gpt-oss-safeguard-20b) | neural-model | 13 GB | ≤16 GB | nvidia, apple, amd | Apache-2.0 | active |
| [Guardrails AI, LLM Guard (archived), Invariant Guardrails and Snyk agent-scan](#guardrails-ai-llm-guard-archived-invariant-guardrails-and-snyk-agent-scan) | library | ? | ? | cpu, nvidia | Apache-2.0 (Guardrails AI, Invariant, Snyk agent-scan); MIT (LLM Guard) | maintained |
| [LlamaFirewall](#llamafirewall) | library | 0.5 GB | ≤16 GB | cpu, nvidia, apple | Framework MIT; PromptGuard 2 weights under the Llama 4 Community Licence and gated (manual approval on Hugging Face) | maintained |
| [Meta SecAlign (8B; community Qwen3 variants)](#meta-secalign-8b-community-qwen3-variants) | neural-model | 5 GB | ≤16 GB | nvidia, amd, apple | Llama community licences for weights (commercial use allowed); code CC-BY-NC (non-commercial) | maintained |
| [Microsoft Agent Governance Toolkit](#microsoft-agent-governance-toolkit) | library | ? | ? | cpu | MIT | active |
| [NeMo Guardrails](#nemo-guardrails) | library | ? | ? | cpu, nvidia | Apache-2.0 | active |
| [NeuralTrust prompt-guard-oss-small](#neuraltrust-prompt-guard-oss-small) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | MIT | active |
| [Progent](#progent) | library | ? | ? | cpu | MIT | maintained |
| [ProtectAI deberta-v3-small-prompt-injection-v2](#protectai-deberta-v3-small-prompt-injection-v2) | neural-model | 0.6 GB | ≤16 GB | cpu, nvidia, apple | Apache-2.0 (auto-gated on Hugging Face) | maintained |
| [Qwen3Guard-Gen (0.6B, 4B, 8B)](#qwen3guard-gen-06b-4b-8b) | neural-model | 1.5 GB | ≤16 GB | cpu, nvidia, apple, amd | Apache-2.0 | active |
| [Vela agent guard (secrets, injection, risky tool calls)](#vela-agent-guard-secrets-injection-risky-tool-calls) | neural-model | 2 GB | ≤16 GB | nvidia | Apache-2.0 | active |
| [ZeroLeaks shield-small](#zeroleaks-shield-small) | neural-model | 0.3 GB | ≤16 GB | cpu | CC-BY-NC-4.0 (non-commercial) | active |
| [CaMeL (CApabilities for MachinE Learning)](#camel-capabilities-for-machine-learning) | classical-method | ? | ? | cpu | Apache-2.0 | stale |
| [FIDES (Flow Integrity Deterministic Enforcement System)](#fides-flow-integrity-deterministic-enforcement-system) | classical-method | ? | ? | cpu | MIT | stale |
| [ShieldAgent](#shieldagent) | neural-model | 5 GB | ≤16 GB | nvidia, amd, apple | MIT | stale |

## Entries

### AgentDoG (Jev, Jev-FG: Qwen3.5 0.8B, 2B, 4B; Llama-3.1 8B)

**neural-model** · by AI45Research (Shanghai AI Laboratory) · 0.8B-8B params · needs about 2 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Apache-2.0 (Qwen3.5 versions); Llama 3.1 licence (8B) · released 2026-11 · active

- **What it does:** Guardrail models that read an agent's whole trajectory and judge whether it is safe; the fine-grained (FG) versions also label failure mode, real-world harm and risk source. They score label tokens in a single forward pass instead of generating text.
- **Good at:** Small enough to run beside an agent; trajectory-level view rather than single-message screening; step-level (pre-execution) mode.
- **Weak at:** Scores are not shown to be calibrated; truncation can drop evidence; each checkpoint needs its own prompt and token map; a passing verdict does not make a deployment safe.
- **Research note (no link, unverified):** Released at the end of November 2026 so there is no community feedback yet; the card itself lists the limits.
- **Links:** [Hugging Face](https://huggingface.co/AI45Research/AgentDoG-Jev-FG-Qwen3.5-2B)
- **Family** (as declared on Hugging Face): fine-tuned from [AI45Research/AgentDoG1.5-FG-Qwen3.5-2B](https://huggingface.co/AI45Research/AgentDoG1.5-FG-Qwen3.5-2B)
- **Popularity:** 1,224 recent downloads · licence on record: apache-2.0

### AgentDojo

**tool-app** · by ETH Zurich (SPY Lab) · memory need unknown · runs on cpu · licence: MIT · released 2024 · maintained

- **What it does:** A dynamic environment for evaluating attacks and defences against prompt injection in tool-using agents; the shared test bed for CaMeL, Progent, SecAlign and many others.
- **Good at:** Reproducible comparisons; MIT licence.
- **Weak at:** Mostly static attack templates; a 2026 paper argues defences that look good on it may not hold up in dynamic real-world use.
- **Research note (no link, unverified):** Central to the literature; critics say passing AgentDojo is not proof of deployability.
- **Links:** [Repo](https://github.com/ethz-spylab/agentdojo) · [Paper](https://arxiv.org/abs/2602.03117)
- **Popularity:** 1,095 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=43377971) · [2](https://github.com/ethz-spylab/agentdojo/issues/135)

### AgentSpec

**library** · by academic (haoyuwang99) · memory need unknown · runs on cpu · licence: not stated in the repository · released 2025 · maintained

- **What it does:** A runtime-enforcement DSL that triggers rules at tool-call level to constrain what an agent may do.
- **Good at:** Declarative rules at the tool-call boundary.
- **Weak at:** No licence stated; small project; no independent benchmarks found.
- **Research note (no link, unverified):** Mentioned in comparisons only.
- **Links:** [Repo](https://github.com/haoyuwang99/AgentSpec)
- **Popularity:** 72 GitHub stars
- **How it works, from the project's page** (picked by a model, not rewritten): “AgentSpec is a framework for enforcing safety in Large Language Model (LLM) agents via user-defined rules.” “It provides a programmable enforcement interface that integrates with LangChain and supports safety enforcement across embodied environments, code execution, and tool-using agents.” [source](https://github.com/haoyuwang99/AgentSpec)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48970712) · [2](https://github.com/haoyuwang99/AgentSpec/issues/1)

### Anthropic sandbox-runtime, bubblewrap and firejail

**tool-app** · by Anthropic / Flatpak project / Firejail · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (sandbox-runtime); LGPL-2.0-or-later for bubblewrap (GitHub reports NOASSERTION; verify); GPL-2.0 (firejail) · released 2025 · active

- **What it does:** OS-level confinement for agent processes: sandbox-runtime enforces filesystem and network restrictions on arbitrary processes, bubblewrap and firejail use Linux namespaces and seccomp. They contain damage even when a model is fooled.
- **Good at:** Strong, coarse containment independent of any model; widely used underneath agent tools.
- **Weak at:** Do not track data provenance and can be coarse or annoying; need correct allow-lists.
- **What people say:** Users of sandbox-runtime report that it leaves dotfiles and directories such as .claude and .env in the working directory during command runs, and that they persist after a SIGKILL. One report says sandboxed processes on macOS can enumerate and read other processes' arguments and environment variables. A fix forwards terminal resize signals into bubblewrap sessions so full-screen TUIs redraw correctly.
- **Links:** [Repo](https://github.com/anthropics/sandbox-runtime) · [Home](https://github.com/containers/bubblewrap)
- **Discussion:** [1](https://github.com/anthropics/sandbox-runtime/issues/139) · [2](https://github.com/anthropics/sandbox-runtime/issues/85) · [3](https://github.com/anthropics/sandbox-runtime/issues/160) · [4](https://github.com/anthropics/sandbox-runtime/pull/652)
- **Popularity:** 7,382 GitHub stars · licence on record: Apache-2.0
- **When to use it, from the project's page** (picked by a model, not rewritten): “A key use case is sandboxing Model Context Protocol (MCP) servers to restrict their capabilities.” [source](https://github.com/anthropics/sandbox-runtime)

### bert-tiny-injection-detector

**neural-model** · by community (marklkelly) · 4.4M params · needs about 50 MB of memory (estimate) · runs on cpu, browser, mcu · licence: Apache-2.0 · released 2026-03 · active

- **What it does:** A 4.4M-parameter BERT-tiny English prompt-injection classifier distilled from a DeBERTa-v3-small teacher, with FP32 and INT8 ONNX for edge runtimes.
- **Good at:** Microsecond-to-millisecond CPU inference and tiny download; suits edge or WASM pre-filters.
- **Weak at:** English only; a tiny encoder will miss paraphrased or long-context attacks.
- **Research note (no link, unverified):** Little discussion beyond its card; treat as a cheap first-stage filter, not a defence on its own.
- **Links:** [Hugging Face](https://huggingface.co/marklkelly/bert-tiny-injection-detector)
- **Family** (as declared on Hugging Face): fine-tuned from [prajjwal1/bert-tiny](https://huggingface.co/prajjwal1/bert-tiny)
- **Popularity:** 1 Hugging Face likes · 1,762 recent downloads · licence on record: apache-2.0

### electra-small-prompt-injection-v1

**neural-model** · by community (DeshwalX) · 14M params · needs about 0.1 GB of memory (estimate) · runs on cpu, browser · licence: unknown (check card) · released 2026 · active

- **What it does:** An ELECTRA-small multi-label guard scoring prompt adversarial, prompt harmful, response harmful and response refusal in one pass.
- **Good at:** Very low latency, handles both prompt and response sides.
- **Weak at:** A reviewer found misses in some non-English text and on attacks placed mid-way in long text, false alarms on quoted or documented injection strings, and scores that shift when a response is appended.
- **What people say:** A Hugging Face forum reviewer called the English prompt-side result a sound baseline but said the task definition and evaluation need fixing before scaling up.
- **Links:** [Hugging Face](https://huggingface.co/DeshwalX/electra-small-prompt-injection-v1)
- **Discussion:** [1](https://discuss.huggingface.co/t/i-trained-a-prompt-injection-classifier-using-a-14m-parameter-discriminator/177768)

### Galvanize-3

**neural-model** · by community (usezn) · 140M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** A 140M-parameter prompt-injection classifier on the same mmBERT-small base as NeuralTrust's model.
- **Good at:** Permissive licence and CPU speed.
- **Weak at:** Brand new, only self-reported numbers, almost no users.
- **What people say:** No community discussion linked yet.
- **Links:** [Hugging Face](https://huggingface.co/usezn/Galvanize-3)
- **Family** (as declared on Hugging Face): fine-tuned from [Horizon-Labs prompt-injection-guard (small 141M / base)](../tiny-tinyml-on-device/tiny-jailbreak-guard-classifiers.md#horizon-labs-prompt-injection-guard-small-141m--base)
- **Popularity:** 3 Hugging Face likes · 221 recent downloads · licence on record: apache-2.0

### gpt-oss-safeguard-20b

**neural-model** · by OpenAI (with ROOST) · 21B total, ~3.6B active (MoE) params · needs about 13 GB of memory (estimate) · runs on nvidia, apple, amd · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** An open-weight reasoning model fine-tuned from gpt-oss-20b that takes your own written safety policy at inference time and classifies content against it, explaining its reasoning.
- **Good at:** Bring-your-own-policy classification without retraining; MXFP4 weights sit around 13 GB so it fits a 16 GB card.
- **Weak at:** Slower and heavier than encoder classifiers; tight on 16 GB with long policies and context.
- **What people say:** One practitioner says they use gpt-oss-safeguard-20b for some tasks, mainly moderation, and that its current low per-token pricing makes it a case where dedicated fast, cheap chips could pay off. The other comment only lists it among models available on a hosting provider, with no opinion on quality.
- **Links:** [Hugging Face](https://huggingface.co/openai/gpt-oss-safeguard-20b) · [Paper](https://arxiv.org/abs/2508.10925)
- **Family** (as declared on Hugging Face): fine-tuned from [gpt-oss-20b as a local agent model](../agents-safety/local-coding-agent-harnesses-and-chat-template-compatibility-openhands.md#gpt-oss-20b-as-a-local-agent-model)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49819683)
- **Popularity:** 284 Hugging Face likes · 49,316 recent downloads · licence on record: apache-2.0
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=48366696)

### Guardrails AI, LLM Guard (archived), Invariant Guardrails and Snyk agent-scan

**library** · by Guardrails AI / Protect AI / Invariant Labs / Snyk · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 (Guardrails AI, Invariant, Snyk agent-scan); MIT (LLM Guard) · released 2023 · maintained

- **What it does:** Guardrails AI validates LLM output; LLM Guard (Protect AI) was a scanner toolkit and is now archived; Invariant Guardrails is a rule language over agent traces; Snyk agent-scan scans agents, MCP servers and skills for tool-poisoning and similar flaws.
- **Good at:** Rule languages and scanners that sit outside the model; Snyk's scanner is actively developed (about 3.3k stars).
- **Weak at:** LLM Guard is archived; Invariant has been quiet since January 2026.
- **Research note (no link, unverified):** Community comparison repos test them side by side; production reports are scarce.
- **Links:** [Repo](https://github.com/guardrails-ai/guardrails) · [Home](https://github.com/snyk/agent-scan)
- **Popularity:** 7,659 GitHub stars · licence on record: Apache-2.0

### LlamaFirewall

**library** · by Meta (PurpleLlama) · PromptGuard 2 86M (22M variant) plus optional LLM auditor; the 86M card's safetensors count is ~279M because of the multilingual embedding table params · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Framework MIT; PromptGuard 2 weights under the Llama 4 Community Licence and gated (manual approval on Hugging Face) · released 2025-04 · maintained

- **What it does:** A Python framework of scanners: PromptGuard 2 (small BERT-style injection/jailbreak classifier), AlignmentCheck (an LLM auditing the agent's reasoning for goal hijack) and CodeShield (Semgrep/regex checks on generated code), with regex and custom scanners.
- **Good at:** Pip-installable, layered, and its small classifier runs locally on CPU.
- **Weak at:** AlignmentCheck is documented as needing an external LLM API key, so it is not fully local; model downloads need Hugging Face access and Llama licence acceptance; CodeShield covers eight languages. The classifier weights are gated and licence-restricted even though the framework code is MIT.
- **What people say:** There is little direct user talk about LlamaFirewall itself. A contributor expanded its default RegexScanner patterns with community agent-threat rules, and a user reported a DeprecationWarning when running CodeShield, one of its scanners.
- **Links:** [Repo](https://github.com/meta-llama/PurpleLlama/tree/main/LlamaFirewall) · [Paper](https://arxiv.org/pdf/2505.03574)
- **Discussion:** [1](https://github.com/meta-llama/PurpleLlama/pull/206) · [2](https://github.com/meta-llama/PurpleLlama/pull/83)
- **Popularity:** 4,500 GitHub stars
- **Discussions that name it:** [1](https://github.com/meta-llama/PurpleLlama/issues/7)

### Meta SecAlign (8B; community Qwen3 variants)

**neural-model** · by Meta FAIR (and community) · 8B (also 70B) params · needs about 5 GB of memory (estimate) · runs on nvidia, amd, apple · licence: Llama community licences for weights (commercial use allowed); code CC-BY-NC (non-commercial) · released 2025-06 · maintained

- **What it does:** Llama-3.1-8B-Instruct (and 70B) defensively fine-tuned with the SecAlign++ recipe so the model itself ignores injected instructions in data, delivered as a LoRA with an interpolation knob (lora_alpha) between utility and security. Community ports onto Qwen3-4B and Qwen3.6-27B exist.
- **Good at:** No runtime wrapper needed; the 8B evaluates on one 16 GB GPU; weights open for commercial use.
- **Weak at:** Training code is non-commercial; weights are gated; defends the model, not the whole system; security gains still depend on the attack suite used.
- **What people say:** Practitioner reports are thin and mostly come from GitHub issues: one user could not reproduce the paper's results on the latest AgentDojo version and saw very different numbers, and another hit a TypeError when running the setup script from the README steps. The Hacker News comments are unrelated to this model.
- **Links:** [Hugging Face](https://huggingface.co/facebook/Meta-SecAlign-8B) · [Repo](https://github.com/facebookresearch/Meta_SecAlign)
- **Family** (as declared on Hugging Face): adapter on [Llama 3.1 8B Instruct](../general-purpose-local-llms/general-purpose-small-chat-and-reasoning-llms-1-14b.md#llama-31-8b-instruct)
- **Discussion:** [1](https://github.com/facebookresearch/Meta_SecAlign/issues/5) · [2](https://github.com/facebookresearch/Meta_SecAlign/issues/3)
- **Popularity:** 76 GitHub stars · 23 Hugging Face likes · 554 recent downloads · licence on record: llama3.1

### Microsoft Agent Governance Toolkit

**library** · by Microsoft · memory need unknown · runs on cpu · licence: MIT · released 2026 · active

- **What it does:** Policy enforcement, zero-trust identity, execution sandboxing and reliability engineering for AI agents.
- **Good at:** Broad governance layer from a major vendor; fast-moving repository.
- **Weak at:** Large surface area; independent hands-on reports are not yet available.
- **Research note (no link, unverified):** Visible on GitHub (about 6.6k stars) but not yet discussed in depth in practitioner threads.
- **Links:** [Repo](https://github.com/microsoft/agent-governance-toolkit)
- **Popularity:** 6,636 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=49285257)

### NeMo Guardrails

**library** · by NVIDIA · memory need unknown · runs on cpu, nvidia · licence: Apache-2.0 · released 2023 · active

- **What it does:** A programmable guardrails library (Colang flows, input/output/dialog/execution rails) for LLM and agentic apps; can call local models.
- **Good at:** Mature, actively maintained (7.6k stars, commits within a day); many integrations.
- **Weak at:** GitHub shows the licence as NOASSERTION though the LICENSE file is Apache-2.0; rails mostly rely on LLM or classifier calls, so cost and latency add up.
- **Research note (no link, unverified):** Frequently benchmarked against LlamaFirewall and LLM Guard in community comparison repos.
- **Links:** [Repo](https://github.com/NVIDIA-NeMo/Guardrails)
- **Popularity:** 7,628 GitHub stars
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=47047699) · [2](https://news.ycombinator.com/item?id=48201768)

### NeuralTrust prompt-guard-oss-small

**neural-model** · by NeuralTrust · 140M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT · released 2026-08 · active

- **What it does:** A multilingual prompt-injection and jailbreak binary classifier built on mmBERT-small (ModernBERT-style), shipped in ONNX and safetensors.
- **Good at:** Permissive licence, CPU-friendly, covers several European languages and Turkish.
- **Weak at:** Binary only (no category), young model with little independent testing; scores are the author's own.
- **What people say:** Practitioner reports are thin. The only third-party comparisons found come from rival classifier authors, not everyday users. In their evaluations on external prompt-injection sets, NeuralTrust's small model scored roughly level with Llama Prompt Guard 2 86M. It trailed several other open classifiers, including deepset, PIGuard and ProtectAI v2. It has also been included in an open benchmark of classifiers run as guardrails behind an agent gateway.
- **Links:** [Hugging Face](https://huggingface.co/NeuralTrust/prompt-guard-oss-small)
- **Family** (as declared on Hugging Face): quantized from [jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- **Discussion:** [1](https://huggingface.co/Horizon-Labs/prompt-injection-guard-base) · [2](https://huggingface.co/nokkela-ai/prompt-injection-guard-base) · [3](https://github.com/paurosello/prompt-injection-guard-bench)
- **Popularity:** 1 Hugging Face likes · 1,038 recent downloads · licence on record: mit

### Progent

**library** · by UC Berkeley (Sunblaze) · memory need unknown · runs on cpu · licence: MIT · released 2025-04 · maintained

- **What it does:** A privilege-control reference monitor between agent and tools: fine-grained rules say which tools can be called, with which arguments and under what conditions, and the policy can be updated as the task proceeds.
- **Good at:** Cheap deterministic layer that keeps legitimate use working; MIT.
- **Weak at:** One analysis reports it struggles to assign accurate privileges for large toolsets; evaluated mainly on AgentDojo.
- **Research note (no link, unverified):** Typically cited as the practical sibling of CaMeL; the authors themselves caution results were on a small open model with limited attack styles.
- **Links:** [Repo](https://github.com/sunblaze-ucb/progent)
- **Popularity:** 61 GitHub stars · licence on record: MIT
- **Discussions that name it:** [1](https://github.com/sunblaze-ucb/progent/issues/3) · [2](https://github.com/sunblaze-ucb/progent/issues/4)

### ProtectAI deberta-v3-small-prompt-injection-v2

**neural-model** · by Protect AI · ~142M params · needs about 0.6 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: Apache-2.0 (auto-gated on Hugging Face) · released 2024-04 · maintained

- **What it does:** Widely used DeBERTa-v3-small prompt-injection classifier, the small sibling of ProtectAI's base model used by LLM Guard.
- **Good at:** Long-standing default for injection scanning on CPU; easy transformers pipeline.
- **Weak at:** English only; does not flag jailbreaks of the role-play kind reliably per its own scope notes; ageing.
- **Research note (no link, unverified):** Seen as the common baseline other small injection models compare against.
- **Links:** [Hugging Face](https://huggingface.co/protectai/deberta-v3-small-prompt-injection-v2)
- **Family** (as declared on Hugging Face): quantized from [microsoft/deberta-v3-small](https://huggingface.co/microsoft/deberta-v3-small)
- **Popularity:** 9 Hugging Face likes · 2,755 recent downloads · licence on record: apache-2.0

### Qwen3Guard-Gen (0.6B, 4B, 8B)

**neural-model** · by Alibaba Qwen · 0.6B (751M counted), 4B, 8B params · needs about 1.5 GB of memory (estimate) · runs on cpu, nvidia, apple, amd · licence: Apache-2.0 · released 2025-09 · active

- **What it does:** Generative guard models that label prompts and responses as safe, controversial or unsafe with a category, across 119 languages; a separate streaming variant checks output token by token.
- **Good at:** Multilingual moderation at sizes that run on a laptop; three-level severity rather than binary.
- **Weak at:** Content-safety focus rather than agent tool-call risk or injection; categories are fixed.
- **What people say:** The only report is of Qwen3Guard-Gen-4B being used for moderation on talkie-1930, where a question about whether communism could succeed in China was flagged as "potentially inappropriate." That suggests it can be cautious on politically sensitive topics.
- **Links:** [Hugging Face](https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B) · [Paper](https://arxiv.org/abs/2510.14276)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen3 0.6B and 1.7B](../how-people-use-them-app-level-categories/background-task-models-for-chat-apps.md#qwen3-06b-and-17b)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47986922)
- **Popularity:** 97 Hugging Face likes · 90,442 recent downloads · licence on record: apache-2.0

### Vela agent guard (secrets, injection, risky tool calls)

**neural-model** · by VelaOrg (community) · 5.4M heads on a frozen 0.8B or 4B backbone params · needs about 2 GB of memory (estimate) · runs on nvidia · licence: Apache-2.0 · released 2026-10 · active

- **What it does:** Small trained heads on top of a frozen Vela 2.0 backbone that scan for secrets, check whether a tool output tries to instruct the agent, and return allow/confirm/block for risky crypto-wallet style tool calls; stricter of model and rules wins.
- **Good at:** A compact multi-purpose guard demonstrating the heads-on-frozen-backbone pattern.
- **Weak at:** All training data is synthetic; the 0.8B size misses about one in five injections in the authors' test; English only; designed for wallet-style tools.
- **Research note (no link, unverified):** A community project, not affiliated with the backbone's authors; the authors present it as one layer of defence only.
- **Links:** [Hugging Face](https://huggingface.co/VelaOrg/vela-agent-guard)
- **Family** (as declared on Hugging Face): adapter on [vllm-sr/Vela-2.0-0.8B](https://huggingface.co/vllm-sr/Vela-2.0-0.8B)
- **Popularity:** 57 recent downloads · licence on record: apache-2.0

### ZeroLeaks shield-small

**neural-model** · by ZeroLeaks · ~118M (int8 ONNX ~135 MB) params · needs about 0.3 GB of memory (estimate) · runs on cpu · licence: CC-BY-NC-4.0 (non-commercial) · released 2026-10 · active

- **What it does:** Multilingual prompt-injection and jailbreak classifier on multilingual-e5-small, shipped as int8 ONNX.
- **Good at:** Smallest multilingual footprint of the injection classifiers.
- **Weak at:** Non-commercial licence blocks product use without a separate deal.
- **Research note (no link, unverified):** Almost no community feedback yet.
- **Links:** [Hugging Face](https://huggingface.co/ZeroLeaks/shield-small)
- **Family** (as declared on Hugging Face): fine-tuned from [multilingual-e5 (small / base / large)](../retrieval-embeddings/text-embeddings.md#multilingual-e5-small--base--large)
- **Popularity:** 2 Hugging Face likes · 192 recent downloads · licence on record: cc-by-nc-4.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Shield Small is a 118M-parameter classifier for prompt injection and jailbreak detection.” [source](https://huggingface.co/ZeroLeaks/shield-small)

### CaMeL (CApabilities for MachinE Learning)

**classical-method** · by Google DeepMind / Google Research · n/a (needs a planner LLM and a reader LLM) params · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2025-03 · stale

- **What it does:** Separates a privileged LLM that plans from trusted user text and a quarantined LLM that reads untrusted data without tool access; a custom interpreter tracks provenance and blocks tool calls when tainted data reaches control flow. The repository is a research artefact that reproduces the paper.
- **Good at:** A deterministic design that does not rely on spotting attacks; the most-cited by-design defence.
- **Weak at:** Repo says it is not a Google product, may contain interpreter bugs and is unsupported; requires restructuring the agent; defaults to cloud model APIs; does not stop text-only social engineering; users must confirm many actions.
- **What people say:** Simon Willison called it the first credible mitigation he had seen but said it 'limits the usefulness a lot'; other commenters note it is necessary but not sufficient and does not cover attacks that mislead the user with text alone.
- **Links:** [Repo](https://github.com/google-research/camel-prompt-injection) · [Paper](https://arxiv.org/abs/2503.18813)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43733683)
- **Popularity:** 432 GitHub stars · licence on record: Apache-2.0
- **Discussions that name it:** [1](https://github.com/google-research/camel-prompt-injection/pull/5) · [2](https://github.com/google-research/camel-prompt-injection/pull/4) · [3](https://github.com/google-research/camel-prompt-injection/pull/3)

### FIDES (Flow Integrity Deterministic Enforcement System)

**classical-method** · by Microsoft · memory need unknown · runs on cpu · licence: MIT · released 2025-05 · stale

- **What it does:** Information-flow control for agents: data entering the agent carries integrity labels and each tool call is checked against a policy; risky outputs are kept in quarantined variables.
- **Good at:** Principled, deterministic enforcement with explicit policies.
- **Weak at:** Protection is only as good as the policies; repository untouched since May 2025.
- **Research note (no link, unverified):** Discussed alongside CaMeL and Progent in 2026 write-ups as part of the 'out-of-band' family; few reports of production use.
- **Links:** [Repo](https://github.com/microsoft/fides)
- **Popularity:** 129 GitHub stars · licence on record: MIT

### ShieldAgent

**neural-model** · by Tsinghua COAI (thu-coai) · 7.6B params · needs about 5 GB of memory (estimate) · runs on nvidia, amd, apple · licence: MIT · released 2025-02 · stale

- **What it does:** A guardrail agent that checks an agent's action trajectory against safety rules written as verifiable policies, on a Qwen2.5-7B base.
- **Good at:** Early open example of policy-reasoning guardrails for agents; MIT.
- **Weak at:** No updates since February 2025; superseded in attention by AgentDoG-style models.
- **Research note (no link, unverified):** A few thousand downloads.
- **Links:** [Hugging Face](https://huggingface.co/thu-coai/ShieldAgent)
- **Popularity:** 5 Hugging Face likes · 2,541 recent downloads · licence on record: mit
- **How it works, from the project's page** (picked by a model, not rewritten): “This repository provides the ShieldAgent model, a fine-tuned safety judgment model for assessing behavioral safety of LLM agents and generating detailed explanations, applied in Agent-SafetyBench.” [source](https://huggingface.co/thu-coai/ShieldAgent)

## Where to watch

- meta-llama/PurpleLlama (LlamaFirewall)
- google-research/camel-prompt-injection and follow-ups (multi-agent CaMeL)
- sunblaze-ucb/progent, microsoft/fides, ethz-spylab/agentdojo
- AI45Research on Hugging Face (AgentDoG)
- Simon Willison's writing on prompt injection
- arXiv searches: prompt injection defence agents, out-of-band enforcement
