# General-purpose and personal autonomous agents that run on local models (OpenClaw, Hermes Agent, Agent Zero, Open Interpreter, OpenManus)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 9 entries · maturity: early · researched 2026-12-10*

Personal and general-purpose agents that take a goal, plan steps, use tools and can run on a machine the user controls.

**Uses:** Personal assistant that acts through chat apps; Running multi-step tasks on a local machine; Writing and running code to finish a goal; Research and prototyping of agent loops

## State of play

Autonomous general agents are the most visible part of this area, but the ones that work reliably with small local models are few. Several of the best-known projects were built for hosted frontier models and still document hosted providers as the default. Projects such as OpenClaw and Hermes Agent are newly active, while earlier projects such as OpenManus, Open Interpreter and BabyAGI have slowed or been superseded. Sandboxing is mostly left to the user: Docker is the common approach, and code execution on the host is the default in several tools. Small local models tend to need prompt tuning and clearer tool schemas to stay on task.

## What's still missing

Few of these tools are tested end to end with small local models through Ollama, llama.cpp or vLLM, and the pages read did not confirm that for most entries. Licences changed between versions for Open Interpreter, and the licence of Agent Zero could not be read. Hosted-provider defaults and paid tiers are common and must be checked before use. Sandboxing is not enforced by default in most tools.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Agent Zero](#agent-zero) | tool-app | ? | ? | cpu, apple, nvidia | unknown | active |
| [Hermes Agent](#hermes-agent) | tool-app | ? | ? | cpu, apple, nvidia | MIT | active |
| [nanobot](#nanobot) | tool-app | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [OpenClaw](#openclaw) | tool-app | ? | ? | cpu, apple, nvidia | MIT | active |
| [OWL (CAMEL)](#owl-camel) | tool-app | ? | ? | cpu, apple, nvidia | Apache-2.0 (camel-ai package metadata) | active |
| [smolagents](#smolagents) | library | ? | ? | cpu, apple, nvidia | unknown (PyPI metadata does not state it) | active |
| [BabyAGI](#babyagi) | tool-app | ? | ? | cpu | MIT (npm port metadata) | superseded |
| [Open Interpreter](#open-interpreter) | tool-app | ? | ? | cpu, apple, nvidia | AGPL-3.0 for the Python codebase per third-party reviews; Apache-2.0 claimed for a later Rust rewrite (unconfirmed) | stale |
| [OpenManus](#openmanus) | tool-app | ? | ? | cpu, apple, nvidia | MIT per a fork listing; unverified against the official LICENSE | stale |

## Entries

### Agent Zero

**tool-app** · by Agent0 (agent0ai) · memory need unknown · runs on cpu, apple, nvidia · licence: unknown · released unknown · active

- **What it does:** Open agentic framework that runs in Docker, with the agent writing and running code, using tools and sub-agents.
- **Good at:** Docker-first install that runs on a workstation or a small server; local models through Ollama are reported in third-party guides.
- **Weak at:** The licence and README could not be read (GitHub is blocked), so the licence is unverified. Guides that describe Ollama also say an API key is still needed for some setups. Small local models need prompt tuning.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://agent-zero.ai/)

### Hermes Agent

**tool-app** · by Nous Research · memory need unknown · runs on cpu, apple, nvidia · licence: MIT · released 2026-07 · active

- **What it does:** Self-improving autonomous agent that creates skills after complex tasks, improves them during use and searches past sessions.
- **Good at:** Model-agnostic: the official site lists Nous Portal, OpenRouter, OpenAI and your own endpoint, and models are switched with a single command. Ships a single install script for Linux, macOS, WSL2 and Termux.
- **Weak at:** Whether a fully offline local model works without a hosted provider is not confirmed by the pages read. Third-party reviews describe its security profile as permission-hungry.
- **What people say:** One commenter runs Hermes Agent on a virtual machine to publish a site from their notes. Another objects that its background subagents run persistently, which they consider a poor choice if keeping usage down matters.
- **Links:** [Home](https://hermes-agent.nousresearch.com/docs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50836056) · [2](https://news.ycombinator.com/item?id=50832197)

### nanobot

**tool-app** · by HKUDS · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2026-02 · active

- **What it does:** Lightweight personal AI assistant framework that connects to chat apps such as Feishu, WeChat, WhatsApp, Email and Mattermost, with MCP presets, memory, and local model presets for Ollama, vLLM and LM Studio.
- **Good at:** Running one personal assistant across several chat channels with local model presets.
- **Weak at:** Its size and comparison claims come from the project's own documentation. The first PyPI release is from February 2026, so the track record is short. Requires Python 3.11 or newer.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/HKUDS/nanobot) · [Home](https://pypi.org/project/nanobot-ai/)

### OpenClaw

**tool-app** · by OpenClaw project · memory need unknown · runs on cpu, apple, nvidia · licence: MIT · released unknown · active

- **What it does:** Open-source personal assistant that runs on your own machine through a local Gateway process and answers you in the chat apps you already use.
- **Good at:** Runs on your hardware with state kept locally; a published secondary source says it can use local GGUF models through Ollama.
- **Weak at:** Broad permissions for the Gateway mean a misconfigured or publicly exposed instance is a risk; a TechRadar article says execution-focused agents of this kind are not secure by default. Local-model setup is described only by secondary sources so far.
- **What people say:** One commenter says setup was simple, especially when Codex helped troubleshoot it. Another says it was everywhere two months earlier and has since gone quiet.
- **Links:** [Repo](https://github.com/openclaw/openclaw) · [Home](https://docs.openclaw.ai/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50817872) · [2](https://news.ycombinator.com/item?id=50804733)

### OWL (CAMEL)

**tool-app** · by CAMEL-AI · memory need unknown · runs on cpu, apple, nvidia · licence: Apache-2.0 (camel-ai package metadata) · released 2025-05 · active

- **What it does:** Multi-agent assistance framework for real-world task automation, built on the CAMEL-AI library, with a research paper behind it.
- **Good at:** Backed by a published paper and an actively released library; supports multi-agent workflows.
- **Weak at:** Running it with a local OpenAI-compatible server is not confirmed from the pages read. Its documentation is larger than what was checked here.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/abs/2505.23885) · [Home](https://docs.camel-ai.org)

### smolagents

**library** · by Hugging Face · memory need unknown · runs on cpu, apple, nvidia · licence: unknown (PyPI metadata does not state it) · released unknown · active

- **What it does:** Minimal Python library in which agents write and run code to call tools or orchestrate other agents.
- **Good at:** Small codebase that is easy to read and works with many model back ends.
- **Weak at:** Licence not confirmed from the metadata read. A library, not a finished agent app, so a user interface must be built around it.
- **What people say:** One commenter who benchmarked several local models says smolagents avoids structured function calling by having the model write code, which helped one model's tool-calling reliability a lot in their tests. Another recommends smolagents as a lightweight option next to heavier frameworks.
- **Links:** [Hugging Face](https://huggingface.co/smolagents) · [Home](https://huggingface.co/docs/smolagents/index)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47816239) · [2](https://news.ycombinator.com/item?id=46308757)

### BabyAGI

**tool-app** · by Yohei Nakajima (original project) · memory need unknown · runs on cpu · licence: MIT (npm port metadata) · released 2023-04 · superseded

- **What it does:** Early task-creation and prioritisation loop that became a template for many later agent projects.
- **Good at:** Historic reference for how a task-list agent loop works.
- **Weak at:** Superseded by newer frameworks; the npm port was last updated in April 2023 and uses hosted models by default.
- **What people say:** One commenter says BabyAGI and similar early projects were simply ahead of their time. Another says that, though similar in approach to a later tool, BabyAGI did not work as well.
- **Links:** [Home](https://registry.npmjs.org/babyagi)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46744391) · [2](https://news.ycombinator.com/item?id=47122190)

### Open Interpreter

**tool-app** · by Open Interpreter project · memory need unknown · runs on cpu, apple, nvidia · licence: AGPL-3.0 for the Python codebase per third-party reviews; Apache-2.0 claimed for a later Rust rewrite (unconfirmed) · released 2024-10 · stale

- **What it does:** Lets a language model run code on your machine to carry out tasks in a terminal-style loop, with local model providers such as Ollama, Llamafile, Jan and LM Studio.
- **Good at:** Long-standing, widely used way to drive a local model with code execution; supports several local providers.
- **Weak at:** The PyPI release read was 0.4.3 from October 2024, so the package looks stale. Code execution runs on the host unless you sandbox it yourself. The licence changed between versions and the current one must be checked in the repository before use.
- **What people say:** One commenter uses its Python version as a general terminal helper. Another describes asking it to decrypt a file and run the needed command.
- **Links:** [Home](https://pypi.org/project/open-interpreter/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=49124625) · [2](https://news.ycombinator.com/item?id=43298893)

### OpenManus

**tool-app** · by FoundationAgents (OpenManus project) · memory need unknown · runs on cpu, apple, nvidia · licence: MIT per a fork listing; unverified against the official LICENSE · released 2025-03 · stale

- **What it does:** Python framework that replicates a general-purpose browser and tool agent, with a main agent, an MCP variant and an experimental multi-agent flow.
- **Good at:** Simple Python setup, with an MCP mode and a data-analysis agent.
- **Weak at:** The last PyPI release read is March 2025, so activity looks slow. Many search hits are unofficial forks. Local-model support is not confirmed from the pages read.
- **What people say:** One commenter tried it and reports it did not work at the time. Another calls it one of several popular, useful open-source LLM tools from Chinese developers.
- **Links:** [Home](https://pypi.org/project/openmanus/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46430619) · [2](https://news.ycombinator.com/item?id=43519657)

## Where to watch

- <https://docs.openclaw.ai/>
- <https://hermes-agent.nousresearch.com/docs>
- <https://agent-zero.ai/>
- <https://docs.camel-ai.org>
