# Pipelines and teams of small specialist models (orchestrator and workers, compound systems)

*Family: [Agents & safety](README.md) · 10 entries · maturity: early · researched 2026-12-05*

Frameworks, reference designs and position papers for systems in which several small models (about 1B to 4B) or tiny encoders each do one narrow job (classify, extract, verify, route, summarise) and a light orchestrator, router or plain code combines their output.

**Uses:** Splitting an agent into per-step small models to cut cost and latency; Local-first assistants where one big model does not fit; Worker pools that read long documents in chunks; Classify-then-escalate designs with a larger model as fallback

## State of play

This is mostly argument, early frameworks and small research results. The best known position paper (NVIDIA Research) and a separate survey both argue for small models by default with a larger fallback, but neither ships a tested stack. On the tooling side, smolagents gives a manager-plus-workers layout that works with local models, Minions shows a worker-pool protocol whose planner is still a cloud model by default, and Kern and nano-agent-core are tiny, young projects. Practitioner write-ups that were opened are mostly about a single small model doing one job (classification or routing) next to larger models, not whole teams of small ones. Reported pain points: swapping different models in and out of GPU memory cost 10 to 20 seconds per swap on consumer hardware in one hobby project; small models added chatter that broke strict output parsing; a small shop saw 8 to 15 second cold starts and two out-of-memory crashes when running a local model beside its agent runtime, and needed a keepalive and a cap on concurrent calls; prompts tuned for hosted models gave poor output on the local one. One preprint on a 7B model found that a five-role pipeline lost accuracy when agents passed JSON to each other, which the authors attribute to error accumulation, and that a plain two-call self-refinement often matched or beat the pipeline. Minions authors report workers under 3B were not effective.

## What's still missing

Independent evidence that stacks of small models beat one larger model: none found. The claims that exist (SLM-MUX, the small-agents workshop paper) come from the authors of those papers on reasoning or GAIA-style tasks, with no code or independent replication found, and the one preprint that tested a pipeline against simpler prompting found the simpler approach as good or better. Missing: all-local reference stacks with 1B-4B orchestrator and workers, measured error compounding over hops, memory-swap budgets for multi-model local setups, and head-to-head tests against one 4B to 8B model with the same tools.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Can Small Agents Collaborate to Beat a Single Large Language Model?](#can-small-agents-collaborate-to-beat-a-single-large-language-model) | classical-method | ? | ? | nvidia | unknown | research |
| [Kern (kern-ai)](#kern-kern-ai) | library | ? | ? | cpu, nvidia, apple | Apache-2.0 | maintained |
| [Minions (local-remote collaboration protocol)](#minions-local-remote-collaboration-protocol) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [MinionsLLM](#minionsllm) | classical-method | ? | ? | cpu, nvidia | unknown | research |
| [nano-agent-core](#nano-agent-core) | library | ? | ? | cpu, nvidia, amd, apple | MIT | maintained |
| [OrchSLM](#orchslm) | classical-method | ? | ? | nvidia | unknown | research |
| [SLM-MUX](#slm-mux) | classical-method | ? | ? | nvidia | unknown | research |
| [Small Language Models are the Future of Agentic AI (position paper)](#small-language-models-are-the-future-of-agentic-ai-position-paper) | classical-method | ? | ? | cpu, nvidia, apple | CC BY 4.0 (paper text) | active |
| [Small Language Models for Agentic Systems: survey](#small-language-models-for-agentic-systems-survey) | classical-method | ? | ? | cpu, nvidia, apple | unknown | active |
| [smolagents](#smolagents) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |

## Entries

### Can Small Agents Collaborate to Beat a Single Large Language Model?

**classical-method** · by Agata Zywot, Xinyi Chen, Yifei Yuan, Anders Sogaard, Maarten de Rijke · small models (sizes not stated on the page) params · memory need unknown · runs on nvidia · licence: unknown · research

- **What it does:** Workshop paper testing one orchestrator plus a few specialised sub-agents with restricted communication on tool-heavy GAIA-style tasks. The authors report that reasoning in the orchestrator gives the biggest gains, reasoning in sub-agents helps little or hurts, and that results depend mainly on orchestrator capacity.
- **Good at:** Useful design hint: spend the capacity on the orchestrator, keep workers plain.
- **Weak at:** Only the abstract was readable; no code, model sizes or details checked. Workshop-level evidence.
- **What people say:** No practitioner reports found.
- **Links:** [Home](https://iclr.cc/virtual/2026/10018422)
- **Discussion:** [1](https://iclr.cc/virtual/2026/10018422)

### Kern (kern-ai)

**library** · by ndxrocks (individual developer) · targets 1B to 7B (README) or 2B to 4B (repo blurb; inconsistent) params · memory need unknown · runs on cpu, nvidia, apple · licence: Apache-2.0 · released unknown · maintained

- **What it does:** Python agent framework tuned for small local models. Replaces big JSON Schema prompts with compact template-style field lists, auto-repairs common malformed JSON, and offers multi-agent teams, tool calling, memory and knowledge bases over any OpenAI-compatible local server (Ollama, llama.cpp, LM Studio, vLLM).
- **Good at:** Direct attention to the small-model formatting problem (broken JSON, long schema prompts) that hurts every hop in a pipeline.
- **Weak at:** Very early: about a dozen commits and almost no users when opened; no published reliability results; model-size range stated inconsistently.
- **Research note (no link, unverified):** No practitioner reports found.
- **Links:** [Repo](https://github.com/ndxrocks/kern)
- **How it works, from the project's page** (picked by a model, not rewritten): “Kern replaces heavyweight JSON Schema prompting with lightweight fill-in-the-blanks templates so constrained models can reliably produce structured outputs.” [source](https://github.com/ndxrocks/kern)

### Minions (local-remote collaboration protocol)

**library** · by HazyResearch (Stanford) · local worker 1B to 8B (examples 3B to 7B) params · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-02 · active

- **What it does:** Protocol where a small on-device model reads long documents and does chunk-level subtasks while a bigger model plans and aggregates. Local backends: Ollama, MLX, llama.cpp, Lemonade (AMD), Tokasaurus (NVIDIA). Note the planner in the standard setup is a cloud model, so only the worker half is local; the repo is useful as a worker-pool design.
- **Good at:** Shows a decompose, execute-in-parallel, aggregate loop with small workers on consumer hardware; cheap reading of long context.
- **Weak at:** The authors report local models below 3B are not effective in the protocol, quality drops as documents get longer, and small models struggle with complex multi-part instructions. The planner is not local by default, so it is not an all-small stack.
- **What people say:** From the authors' own blog: models under 3B were not effective as workers; multi-part instructions were unreliable; the simple chat variant left a 4090 under-used because it does not batch.
- **Links:** [Repo](https://github.com/HazyResearch/minions) · [Paper](https://arxiv.org/abs/2502.15964) · [Home](https://hazyresearch.stanford.edu/blog/2025-02-24-minions)
- **Discussion:** [1](https://hazyresearch.stanford.edu/blog/2025-02-24-minions)

### MinionsLLM

**classical-method** · by Andres Garcia Rincon and Eliseo Ferrante · Gemma 3 1B, 4B and 12B tested params · memory need unknown · runs on cpu, nvidia · licence: unknown · released 2025-08 · research

- **What it does:** Framework for steering multi-agent systems in natural language using behaviour trees and formal grammars, with synthetic data to tune small models to produce valid output. The authors report that smaller models gain most from the tuning, which they say favours compact local models. The project is unrelated to HazyResearch Minions despite the similar name.
- **Good at:** Grammar-constrained output from 1B-4B models for controlling teams of simple agents.
- **Weak at:** Simulation-style environments, not general agent tasks; repository link was not visible on the abstract page.
- **Research note (no link, unverified):** No practitioner reports found.
- **Links:** [Paper](https://arxiv.org/abs/2508.08283)

### nano-agent-core

**library** · by eyoussef (individual developer) · any local open-weight model params · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released unknown · maintained

- **What it does:** Zero-dependency TypeScript orchestrator that routes prompts across local hardware nodes and passes JSON state between agents in a pipeline. Backends: Ollama by default, vLLM and llama.cpp server via OpenAI-compatible mode, custom providers via a small interface.
- **Good at:** Tiny footprint; a readable example of a pipeline of local models with JSON hand-off and load balancing across machines.
- **Weak at:** Very early (a handful of commits when opened). Some load-balancing modes need memory and GPU metrics that custom providers may not report, and the calculator example uses Function() eval, which is unsafe for untrusted input.
- **Research note (no link, unverified):** No practitioner reports found.
- **Links:** [Repo](https://github.com/eyoussef/nano-agent-core)

### OrchSLM

**classical-method** · by Chengxi Zhang, Yu Yao, Zhenting Qi, Hanjun Luo, Yilun Du (NeurIPS 2026 workshop poster) · heterogeneous small models (sizes not stated on the page) params · memory need unknown · runs on nvidia · licence: unknown · research

- **What it does:** Routing framework for pools of small models that each produce candidate answers independently, with a router combining cached outputs. It unifies existing non-interactive orchestration methods and exposes their design choices as parameters to study how results depend on task structure, pool makeup and consensus. The authors argue that debate and iterative verification may be too heavy for small context windows.
- **Good at:** A way to compare orchestration choices for small-model pools instead of guessing.
- **Weak at:** Workshop poster; no code linked on the page and no failure-mode findings visible there.
- **Research note (no link, unverified):** No practitioner reports found.
- **Links:** [Home](https://neurips.cc/virtual/2026/173771)

### SLM-MUX

**classical-method** · by Harvard and collaborators (Chenyu Wang, Yilun Du and others) · several small models (sizes not given on the abstract page) params · memory need unknown · runs on nvidia · licence: unknown · released 2025-10 · research

- **What it does:** Research architecture for combining several small models without having them exchange text: independent answers are combined, with a search step to pick complementary models and a test-time scaling variant. The authors claim a pair of small models can match or beat a much larger single model on some reasoning tasks (their claim, not checked here).
- **Good at:** A concrete non-chatty way to team small models; it is the only item in this chunk whose authors claim a stack of small models beats a larger one.
- **Weak at:** Only the authors' own results, no code link found on the abstract page; reasoning benchmarks, not agent workloads.
- **Research note (no link, unverified):** No practitioner reports found.
- **Links:** [Paper](https://arxiv.org/abs/2510.05077) · [Home](https://slm-mux.github.io/)

### Small Language Models are the Future of Agentic AI (position paper)

**classical-method** · by NVIDIA Research (project page on research.nvidia.com; author affiliations not listed on the arXiv page) · argues for models of about 1B to 12B and below params · memory need unknown · runs on cpu, nvidia, apple · licence: CC BY 4.0 (paper text) · released 2025-06 · active

- **What it does:** Position paper arguing that small models are capable enough, better suited and cheaper for the repetitive, narrow, non-conversational steps inside agents, and that mixed systems (small models by default, a larger model when open conversation is needed) are the natural design. It also outlines a general recipe for converting an LLM-based agent to small models. No code is released.
- **Good at:** A clear shared vocabulary and argument for heterogeneous agent stacks; the conversion recipe is a useful checklist for splitting an agent into per-job small models.
- **Weak at:** It is an argued position, not an experiment; the authors invite critiques and the project page shows none published. No code or reference stack.
- **What people say:** No practitioner reports found on the paper itself. Related first-hand reports opened: a hobby Ollama multi-agent project said swapping different models in and out of GPU memory took 10 to 20 seconds per swap and that small models' extra chatter broke action parsing (fixed with a short token cap and regex extraction); a small shop running a 4B local model as a message classifier beside hosted models for the other agents reported 8 to 15 second cold starts, two out-of-memory crashes in the first week, a cap of three concurrent local calls, separate prompts for local and hosted models, and said code generation and multi-step planning stay on hosted models. A preprint on a 7B local model said a five-role pipeline lost accuracy when agents exchanged JSON and that simple two-call self-refinement often matched it.
- **Links:** [Paper](https://arxiv.org/abs/2506.02153) · [Home](https://research.nvidia.com/labs/lpr/slm-agents)
- **Discussion:** [1](https://dev.to/harishkotra/building-pixel-raiders-an-llm-powered-multi-agent-arena-with-ollama-29fi) · [2](https://dev.to/rapidclaw/running-gemma-3-next-to-your-agent-runtime-notes-from-a-small-shop-c79) · [3](https://www.alphaxiv.org/abs/2607.26922)

### Small Language Models for Agentic Systems: survey

**classical-method** · by Raghav Sharma and Manan Mehta (independent authors) · 1B to 12B surveyed params · memory need unknown · runs on cpu, nvidia, apple · licence: unknown · released 2025-10 · active

- **What it does:** Survey of architectures and deployment trade-offs for small models in agents. Proposes an 'SLM-default, LLM-fallback' design, suggests production metrics (cost per successful task, schema validity rate, energy per request) and lists techniques to close the gap: guided decoding, strict JSON Schema output, LoRA and QLoRA tuning.
- **Good at:** Practical design vocabulary for all-small stacks, especially schema-constrained output and fallback escalation.
- **Weak at:** A survey, not a tested system; the authors themselves say larger models stay better for open-domain reasoning and some long-horizon planning.
- **Research note (no link, unverified):** No practitioner reports found.
- **Links:** [Paper](https://arxiv.org/abs/2510.03847)

### smolagents

**library** · by Hugging Face · model-agnostic; works with local models params · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released unknown · active

- **What it does:** Small Python agent library. CodeAgent writes its actions as Python code; ToolCallingAgent uses ordinary tool calls. A manager agent can call 'managed agents' that each have a name and description, giving an orchestrator-with-workers layout. Local models run through TransformersModel, Ollama or llama.cpp (LlamaCppModel) wrappers.
- **Good at:** Minimal code to wire a manager plus specialist worker agents, each with its own model and tools; easy to point at a local 1B-4B model.
- **Weak at:** The official multi-agent tutorial uses a hosted 80B-A3B model through Inference Providers, not small local models, so small-model team behaviour is untested in the docs. The built-in local Python executor is stated not to be a security boundary; use a sandbox.
- **What people say:** No practitioner reports found.
- **Links:** [Repo](https://github.com/huggingface/smolagents) · [Home](https://huggingface.co/docs/smolagents/index)
- **Discussion:** [1](https://huggingface.co/docs/smolagents/examples/multiagents)
- **How it works, from the project's page** (picked by a model, not rewritten): “Our CodeAgent writes its actions in code (as opposed to "agents being used to write code").” “Our CodeAgent works mostly like classical ReAct agents - the exception being that the LLM engine writes its actions as Python code snippets.” [source](https://github.com/huggingface/smolagents)
- **When not to use it, from the project's page** (picked by a model, not rewritten): “The built-in LocalPythonExecutor is not a security sandbox.” [source](https://github.com/huggingface/smolagents)

## Where to watch

- <https://arxiv.org/abs/2506.02153>
- <https://research.nvidia.com/labs/lpr/slm-agents>
- <https://github.com/huggingface/smolagents>
- <https://github.com/HazyResearch/minions>
- <https://neurips.cc/virtual/2026/173771>
