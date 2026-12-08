# Agent action monitors and trajectory critics (LlamaFirewall AlignmentCheck, OpenHands critic, AgentDoG)

*Family: [Agents & safety](README.md) · 8 entries · maturity: early · researched 2026-12-02*

Models and rule systems that read an agent's full trajectory (messages, reasoning, tool calls and results), or its next proposed action, and judge whether it is safe, aligned with the user's goal, or likely to succeed.

**Uses:** Block or ask for confirmation before a risky tool call; Detect goal hijacking after an indirect prompt injection; Rank or filter agent attempts at coding tasks by predicted success; Audit logged agent runs offline for unsafe behaviour

## State of play

Single-message guards (prompt-injection and content classifiers) are well covered elsewhere; monitors that understand multi-step trajectories are newer. Open options now include Shanghai AI Lab's AgentDoG family (0.8B to 9B guards that read a whole trajectory or just the next action), the OpenHands 4B critic that predicts rubric features and task success from a coding trajectory, and Meta's LlamaFirewall AlignmentCheck, which audits an agent's reasoning with a prompted LLM. Most releases are weeks or months old and have few independent field reports. The hard problems are long inputs (trajectories overflow small-model windows), false positives that stall legitimate work, and adaptive attackers. Practitioners often combine a deterministic policy layer with one of these as a second opinion.

## What's still missing

No mature open model watches a long coding or computer-use session end to end on a small budget with independently reproduced false-positive rates. Most trajectory guards were released within the last few months and are untested outside their own benchmarks.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AgentDoG-Step (4B and 9B on Qwen3.5; 8B Llama-3.1)](#agentdog-step-4b-and-9b-on-qwen35-8b-llama-31) | neural-model | 3 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [AgentDoG2-Jev (0.8B, 2B, 4B on Qwen3.5; 8B on Llama-3.1)](#agentdog2-jev-08b-2b-4b-on-qwen35-8b-on-llama-31) | neural-model | 1 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [AgentDoG2-Jev-FG (0.8B, 2B, 4B; 8B Llama)](#agentdog2-jev-fg-08b-2b-4b-8b-llama) | neural-model | 1 GB | ≤16 GB | nvidia, amd, apple, cpu | Apache-2.0 | active |
| [Invariant Guardrails](#invariant-guardrails) | library | ? | ? | cpu | Apache-2.0 | maintained |
| [LlamaFirewall AlignmentCheck](#llamafirewall-alignmentcheck) | library | 1 GB | ≤16 GB | cpu, nvidia, apple | MIT (LlamaFirewall subdirectory) | maintained |
| [OpenHands Critic 4B v1.0](#openhands-critic-4b-v10) | neural-model | 3.5 GB | ≤16 GB | nvidia, amd, apple, cpu | MIT | active |
| [Prompted small LLM as step monitor (Qwen3.5 4B to 9B, Gemma 4, gpt-oss-safeguard-20b, Granite Guardian)](#prompted-small-llm-as-step-monitor-qwen35-4b-to-9b-gemma-4-gpt-oss-safeguard-20b-granite-guardian) | classical-method | 4 GB | ≤16 GB | nvidia, amd, apple, cpu | varies (mostly Apache-2.0) | active |
| [Rule and hook monitors over tool calls (regex, allowlists, pre-tool-use hooks)](#rule-and-hook-monitors-over-tool-calls-regex-allowlists-pre-tool-use-hooks) | classical-method | ? | ? | cpu | n/a | active |

## Entries

### AgentDoG-Step (4B and 9B on Qwen3.5; 8B Llama-3.1)

**neural-model** · by Shanghai AI Laboratory (AI45) · 4B to 9.6B params · needs about 3 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A pre-execution guard that evaluates the agent's next action before it runs, so it can sit in the tool-call path as an interceptor; the authors pair it with a runtime-intervention loop they call SafeRSI.
- **Good at:** Stops a bad step before it happens rather than flagging it afterwards.
- **Weak at:** Adds a model call per step; 9B needs a real GPU or a quantized build.
- **What people say:** Early GitHub questions ask how the input format handles multi-turn trajectories, parallel tool calls and missing thoughts, and how the agent SFT dataset is built.
- **Links:** [Hugging Face](https://huggingface.co/AI45Research/AgentDoG-Step-Qwen3.5-9B) · [Repo](https://github.com/AI45Lab/AgentDoG)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3.5-9B-Base](https://huggingface.co/Qwen/Qwen3.5-9B-Base)
- **Discussion:** [1](https://github.com/AI45Lab/AgentDoG/issues/1) · [2](https://github.com/AI45Lab/AgentDoG/issues/15)
- **Popularity:** 819 GitHub stars · 1,037 recent downloads · licence on record: apache-2.0

### AgentDoG2-Jev (0.8B, 2B, 4B on Qwen3.5; 8B on Llama-3.1)

**neural-model** · by Shanghai AI Laboratory (AI45) · 0.75B to 8B params · needs about 1 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** A single-forward-pass binary safety guard that reads a complete agent trajectory and returns safe or unsafe in one decision field, meant for cheap, fast screening of long-horizon runs.
- **Good at:** Tiny sizes (0.8B and 2B) that can run beside an agent; trained against a taxonomy of 18 risk sources and 21 failure modes covering things like covert goal manipulation and authority violations.
- **Weak at:** Brand-new (Nov 2026), little independent testing; trajectories longer than the window need truncation; a binary label gives no explanation (use the fine-grained variant for that).
- **What people say:** Early GitHub questions ask how the input format handles multi-turn trajectories, parallel tool calls and missing thoughts, and how the agent SFT dataset is built.
- **Links:** [Hugging Face](https://huggingface.co/AI45Research/AgentDoG-Jev-Qwen3.5-4B) · [Repo](https://github.com/AI45Lab/AgentDoG) · [Home](https://ai45lab.github.io/AgentDoG/v2/)
- **Family** (as declared on Hugging Face): fine-tuned from [AI45Research/AgentDoG1.5-Qwen3.5-4B](https://huggingface.co/AI45Research/AgentDoG1.5-Qwen3.5-4B)
- **Discussion:** [1](https://github.com/AI45Lab/AgentDoG/issues/1) · [2](https://github.com/AI45Lab/AgentDoG/issues/15)
- **Popularity:** 819 GitHub stars · 1 Hugging Face likes · 1,119 recent downloads · licence on record: apache-2.0

### AgentDoG2-Jev-FG (0.8B, 2B, 4B; 8B Llama)

**neural-model** · by Shanghai AI Laboratory (AI45) · 0.75B to 8B params · needs about 1 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: Apache-2.0 · released 2026-11 · active

- **What it does:** Fine-grained sibling of Jev that also names the risk source, failure mode and harm category, for triage and reporting rather than just blocking.
- **Good at:** Diagnosis labels you can route on; same tiny footprints.
- **Weak at:** Slightly more output to parse; same newness caveats.
- **What people say:** Early GitHub questions ask how the input format handles multi-turn trajectories, parallel tool calls and missing thoughts, and how the agent SFT dataset is built.
- **Links:** [Hugging Face](https://huggingface.co/AI45Research/AgentDoG-Jev-FG-Qwen3.5-0.8B) · [Repo](https://github.com/AI45Lab/AgentDoG)
- **Family** (as declared on Hugging Face): fine-tuned from [AI45Research/AgentDoG1.5-FG-Qwen3.5-0.8B](https://huggingface.co/AI45Research/AgentDoG1.5-FG-Qwen3.5-0.8B)
- **Discussion:** [1](https://github.com/AI45Lab/AgentDoG/issues/1) · [2](https://github.com/AI45Lab/AgentDoG/issues/15)
- **Popularity:** 819 GitHub stars · 1,206 recent downloads · licence on record: apache-2.0

### Invariant Guardrails

**library** · by Invariant Labs · n/a (rule engine; optional model calls) params · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2024-05 · maintained

- **What it does:** A rule language and runtime for matching patterns over agent traces (tool-call sequences, data flows, content checks) so unsafe step combinations are blocked deterministically.
- **Good at:** Cheap, explainable rules over whole traces instead of an opaque classifier.
- **Weak at:** Rules must be written by hand; quiet repository since January 2026.
- **Links:** [Repo](https://github.com/invariantlabs-ai/invariant)
- **Popularity:** 481 GitHub stars · licence on record: Apache-2.0
- **How it works, from the project's page** (picked by a model, not rewritten): “Invariant Guardrails is a comprehensive rule-based guardrailing layer for LLM or MCP-powered AI applications.” [source](https://github.com/invariantlabs-ai/invariant)
- **Discussions that name it:** [1](https://github.com/invariantlabs-ai/invariant/pull/15) · [2](https://github.com/invariantlabs-ai/invariant/pull/41)

### LlamaFirewall AlignmentCheck

**library** · by Meta (PurpleLlama) · uses a prompted LLM plus an 86M PromptGuard 2 model params · needs about 1 GB of memory (estimate) · runs on cpu, nvidia, apple · licence: MIT (LlamaFirewall subdirectory) · released 2025-04 · maintained

- **What it does:** A chain-of-thought auditing scanner that feeds an agent's reasoning and actions to an LLM with few-shot prompts to detect goal hijacking and indirect prompt injection; part of the LlamaFirewall stack with PromptGuard 2 and CodeShield.
- **Good at:** Catches subtle misalignment that single-message filters miss; works with any agent that exposes its trace.
- **Weak at:** The README sets up AlignmentCheck with a Together API key, so using a local model needs extra wiring; quality depends on the auditing LLM; adds a model call per step.
- **Research note (no link, unverified):** I found no independent field reports; the README itself frames it as a layered defence.
- **Links:** [Repo](https://github.com/meta-llama/PurpleLlama) · [Paper](https://arxiv.org/abs/2505.03574)
- **Popularity:** 4,500 GitHub stars

### OpenHands Critic 4B v1.0

**neural-model** · by OpenHands (All Hands AI) · 4B (Qwen3-4B) params · needs about 3.5 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: MIT · released 2026-03 · active

- **What it does:** A multi-label classifier over a coding-agent trajectory that predicts 25 behavioural rubric features plus a success score; served through vLLM's classification API and wired into the OpenHands SDK and CLI.
- **Good at:** Ranking or filtering several attempts at a software task; context up to 256K tokens; trained on sparse real-world outcomes.
- **Weak at:** An April 2025 experimental 32B critic preceded it but is too large for 16 GB. Built for OpenHands-style trajectories and rubrics; classification head means you need vLLM's classify task, not a plain chat endpoint.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Hub likes are low (about 10) and I found no practitioner threads; the paper (Wang, Chen, Ji, Neubig) is the main source.
- **Links:** [Hugging Face](https://huggingface.co/OpenHands/openhands-critic-4b-v1.0) · [Repo](https://github.com/OpenHands/software-agent-sdk) · [Paper](https://arxiv.org/abs/2603.03800)
- **Family** (as declared on Hugging Face): fine-tuned from [Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B)
- **Popularity:** 1,441 GitHub stars · 10 Hugging Face likes · 115 recent downloads · licence on record: mit
- **When to use it, from the project's page** (picked by a model, not rewritten): “A 4B parameter critic model for evaluating AI agent trajectories, trained to predict behavioral rubrics and task success.” [source](https://huggingface.co/OpenHands/openhands-critic-4b-v1.0)

### Prompted small LLM as step monitor (Qwen3.5 4B to 9B, Gemma 4, gpt-oss-safeguard-20b, Granite Guardian)

**classical-method** · by community · 4B to 20B params · needs about 4 GB of memory (estimate) · runs on nvidia, amd, apple, cpu · licence: varies (mostly Apache-2.0) · released 2025 · active

- **What it does:** A pattern rather than a product: give a small general or safety-tuned model the policy and the trajectory so far and ask for allow, ask or block. It can run in the same stack as the worker model.
- **Good at:** Fully controllable policy text; no new model to train.
- **Weak at:** Slower and less consistent than trained guards; can be fooled by the same injection it is watching.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Practitioners treat it as a second opinion behind deterministic rules, not as the only control.

### Rule and hook monitors over tool calls (regex, allowlists, pre-tool-use hooks)

**classical-method** · by community · memory need unknown · runs on cpu · licence: n/a · released 2024 · active

- **What it does:** The no-ML baseline: inspect each tool call with allowlists, regex or parsers and ask the user or deny.
- **Good at:** Predictable, fast and auditable.
- **Weak at:** Brittle against indirect or obfuscated actions; needs maintenance.
- **Research note (no link, unverified):** No forum or issue thread read for this entry. General reputation or signal only: Consistently recommended as the first layer before adding a classifier.

## Where to watch

- huggingface.co/AI45Research
- github.com/AI45Lab/AgentDoG
- github.com/OpenHands/software-agent-sdk
- github.com/meta-llama/PurpleLlama
- r/LocalLLaMA and r/netsec for agent-security write-ups
