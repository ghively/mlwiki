# Agent frameworks and SDKs that work with local models (LangGraph, LlamaIndex, smolagents, PydanticAI, CrewAI, AG2, Haystack, Agno)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 22 entries · maturity: moving-fast · researched 2026-12-10*

Python and TypeScript libraries that give a language model tools, memory, state and a control loop, so it can call functions, pass work between steps or agents, and keep going until a task is done.

**Uses:** Route a request through a fixed graph of steps with branches, retries and a saved state that survives a restart.; Let a small model call typed Python functions with validated arguments and return structured results.; Run a small team of role-based agents that hand tasks to each other on one machine.; Build retrieval-augmented question answering over local documents with an indexed pipeline.; Write an agent whose actions are short generated code snippets instead of JSON tool calls.

## State of play

A few large frameworks are widely used for local work: LangGraph and LlamaIndex, plus Haystack for document pipelines. Newer, smaller ones such as PydanticAI, smolagents, Agno and AWS Strands are easier to read and start with. Most of them reach a local model either through a dedicated Ollama provider or through an OpenAI-compatible endpoint served by llama.cpp, vLLM or a similar server, so one agent definition can often run against a local server or a hosted API. Microsoft has placed AutoGen in maintenance mode and named Microsoft Agent Framework as its successor; the community AG2 project continues the original AutoGen line. Practitioner reports say small local models handle one or two tool calls reliably but lose track in long chains, especially when tool descriptions are vague, so shorter chains and a single tool per step are the common workaround. Release cadence is fast, so pin versions before copying examples.

## What's still missing

Few frameworks publish tool-call reliability figures for small local models, and their docs rarely say which local models were tested, so reliability has to be measured per project. Licence information was not confirmed for smolagents and CrewAI, and several package indexes leave the licence field blank; check the LICENSE file in each repository. Tracing, evaluation and deployment features are hosted products for some frameworks, and the open-source package does not include them. Multi-agent coordination with small models still depends heavily on prompt and tool-description quality, and no framework solves that automatically.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AG2](#ag2) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [AgentScope](#agentscope) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Agno](#agno) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [BeeAI Framework](#beeai-framework) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [CAMEL](#camel) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [CrewAI](#crewai) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Deep Agents (deepagents)](#deep-agents-deepagents) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Google Agent Development Kit (ADK)](#google-agent-development-kit-adk) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Haystack](#haystack) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [LangGraph](#langgraph) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Letta](#letta) | tool-app | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Llama Stack](#llama-stack) | library | ? | ? | cpu, nvidia, amd, apple | MIT | maintained |
| [LlamaIndex](#llamaindex) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Mastra](#mastra) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Microsoft Agent Framework](#microsoft-agent-framework) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [OpenAI Agents SDK](#openai-agents-sdk) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [PydanticAI](#pydanticai) | library | ? | ? | cpu, nvidia, amd, apple | MIT | active |
| [Qwen-Agent](#qwen-agent) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | maintained |
| [Semantic Kernel](#semantic-kernel) | library | ? | ? | cpu, nvidia, amd, apple | MIT | maintained |
| [smolagents](#smolagents) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Strands Agents](#strands-agents) | library | ? | ? | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [AutoGen (Microsoft)](#autogen-microsoft) | library | ? | ? | cpu, nvidia, amd, apple | MIT | superseded |

## Entries

### AG2

**library** · by AG2 community project · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-11 · active

- **What it does:** A community continuation of the original AutoGen line, offering conversable agents, group chat and code execution. Its docs describe connecting to local model servers through its LLM configuration.
- **Good at:** Keeps the AutoGen conversation model alive as an open community project with an active release history.
- **Weak at:** API changes across major versions mean older examples often need rewriting.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://pypi.org/pypi/ag2/json) · [Home](https://docs.ag2.ai)

### AgentScope

**library** · by Alibaba (agentscope-ai) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-02 · maintained

- **What it does:** Multi-agent framework built from building blocks for tools (Python functions, MCP servers and skills), models across several providers including Ollama, memory with switchable backends, context compaction, and tool sandboxes that run locally, in Docker or under Bubblewrap.
- **Good at:** Putting several agents together with shared tools, memory and sandboxed code execution in one package.
- **Weak at:** Requires Python 3.11 or newer. The current PyPI line is 2.x, so older tutorials may not match its API.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/agentscope-ai/agentscope) · [Home](https://docs.agentscope.io/)

### Agno

**library** · by Agno Inc. · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-12 · active

- **What it does:** A Python framework for single agents and teams with built-in memory, knowledge bases and tool use. Its local-model options were not checked.
- **Good at:** Agents with memory and knowledge in one package, under a permissive licence.
- **Weak at:** Smaller set of third-party examples than the largest frameworks in the sources checked.
- **What people say:** One commenter argues Agno is lean, with a base Agent class in a single file and few required dependencies. Another built an autonomous, Docker-sandboxed agent on Claude with Agno that adds its own capabilities. A third says that after switching a client project to Agno, the API for some objects was hard to find.
- **Links:** [Repo](https://pypi.org/pypi/agno/json) · [Home](https://docs.agno.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44160405) · [2](https://news.ycombinator.com/item?id=47329087) · [3](https://news.ycombinator.com/item?id=47561818)

### BeeAI Framework

**library** · by i-am-bee (BeeAI project) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-02 · active

- **What it does:** An agent framework in Python and TypeScript with a provider layer that its site says supports Ollama alongside hosted APIs.
- **Good at:** Provider switching with a documented Ollama option.
- **Weak at:** Pre-1.0 version number, so interfaces may still change.
- **What people say:** One commenter names BeeAI as one of two open-source agent frameworks they find interesting, and argues most real agent use cases are closer to workflows.
- **Links:** [Repo](https://pypi.org/pypi/beeai-framework/json) · [Home](https://framework.beeai.dev/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43338196)

### CAMEL

**library** · by CAMEL-AI · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-12 · active

- **What it does:** A research-oriented multi-agent framework with role-playing societies, data-generation pipelines and tool use. Its docs include cookbooks that use local models, which were not run.
- **Good at:** Multi-agent experiments and synthetic data generation.
- **Weak at:** Oriented toward research workflows; production hardening needs more work from the user.
- **What people say:** One commenter reports building a desktop app with CAMEL as its multi-agent framework. Another shares a Colab demo in which CAMEL's role-playing agents plan travel.
- **Links:** [Repo](https://pypi.org/pypi/camel-ai/json) · [Home](https://docs.camel-ai.org)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44736135) · [2](https://news.ycombinator.com/item?id=42851312)

### CrewAI

**library** · by CrewAI · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-11 · active

- **What it does:** A role-based multi-agent framework in which agents with roles and goals run as a crew over a list of tasks, in sequence or under a manager agent. Its LLM connection docs list Ollama and a section on OpenAI-compatible local servers.
- **Good at:** Quick setup for role-based teams, with many example crews in its documentation.
- **Weak at:** Multi-agent runs make many model calls, which is slow on local hardware, and small models often need explicit task descriptions.
- **What people say:** One commenter reports that CrewAI can run a tool up to three times for one action when retries occur, and points to an open issue on the topic.
- **Links:** [Repo](https://pypi.org/pypi/crewai/json) · [Home](https://docs.crewai.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50723915)

### Deep Agents (deepagents)

**library** · by LangChain · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-07 · active

- **What it does:** Agent harness built on LangGraph, with a filesystem, shell access, planning, sub-agent delegation, skills and context management. Self-hosted models are reached through LangChain chat-model integrations, including Ollama, vLLM and llama.cpp.
- **Good at:** Long tasks that need file access, shell commands and delegation to sub-agents, and a ready-made terminal coding agent called Deep Agents Code.
- **Weak at:** Each local backend needs its own LangChain chat-model integration. Requires Python 3.11 or newer.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/langchain-ai/deepagents) · [Home](https://docs.langchain.com/oss/python/deepagents/overview)

### Google Agent Development Kit (ADK)

**library** · by Google · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** An agent toolkit with agents, workflows and tool use. Its documentation includes model pages for Ollama and vLLM alongside hosted Gemini.
- **Good at:** Structured agent and workflow definitions with documented local model providers.
- **Weak at:** Examples and deployment tooling lean toward Google services, so a local setup needs the Ollama or vLLM page.
- **What people say:** One commenter says it is fun to play with, open source, and works with both cloud-hosted and locally run models.
- **Links:** [Repo](https://pypi.org/pypi/google-adk/json) · [Home](https://google.github.io/adk-docs/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45846425)

### Haystack

**library** · by deepset · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-11 · active

- **What it does:** A pipeline framework in which components such as retrievers, generators and file converters are wired into graphs, and agents can be built on the same components. Its docs include an Ollama integration page.
- **Good at:** Document conversion, retrieval and question-answering pipelines with explicit components.
- **Weak at:** Pipeline abstractions add boilerplate for small single-purpose agents.
- **What people say:** One commenter calls Haystack a popular framework for building agents. A commenter from a competing RAG framework suggests it fits projects centred on agents and LLMs more than on retrieval.
- **Links:** [Repo](https://pypi.org/pypi/haystack-ai/json) · [Home](https://haystack.deepset.ai/overview/intro)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48200543) · [2](https://news.ycombinator.com/item?id=38370678)

### LangGraph

**library** · by LangChain · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-01 · active

- **What it does:** A low-level framework that models an agent as a graph of nodes sharing a checkpointed state, so loops, branches and pauses for human input are explicit. Local models are reached through LangChain chat-model integrations such as langchain-ollama, which is published on PyPI.
- **Good at:** Long-running, stateful workflows with explicit control flow and saved checkpoints.
- **Weak at:** Steeper learning curve than higher-level agent helpers, and model wiring is delegated to LangChain integrations.
- **What people say:** Users report that Llama 3.2 served through Ollama returns only tool-call output once tools are bound in LangGraph, and ask how to raise the recursion limit and how to stream LLM tokens from a custom node. One thread reports a Mermaid render timeout for a node named 'A'.
- **Links:** [Repo](https://github.com/langchain-ai/langgraph) · [Home](https://docs.langchain.com/oss/python/langgraph/overview)
- **Discussion:** [1](https://stackoverflow.com/questions/79110089) · [2](https://stackoverflow.com/questions/78337975) · [3](https://stackoverflow.com/questions/78354163) · [4](https://stackoverflow.com/questions/79575640)

### Letta

**tool-app** · by Letta · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-08 · active

- **What it does:** Stateful agents with long-term memory, cross-listed from the memory category. Its PyPI package describes Letta Code, a terminal agent.
- **Good at:** Agents that keep state across sessions.
- **Weak at:** Memory behaviour depends on the model used for memory operations.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://pypi.org/pypi/letta/json) · [Home](https://docs.letta.com)

### Llama Stack

**library** · by Meta · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-09 · maintained

- **What it does:** Open, OpenAI-compatible API server with pluggable providers for inference, vector stores and file search, and a Responses API that runs agentic tool calling with MCP servers. The README describes developing against Ollama and deploying to vLLM with the same API.
- **Good at:** One API surface for inference, retrieval and tools, with swappable backends behind it.
- **Weak at:** Requires Python 3.12 or newer. Much of its value depends on which provider backend is chosen.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/llamastack/llama-stack) · [Home](https://pypi.org/project/llama-stack/)

### LlamaIndex

**library** · by LlamaIndex (run-llama) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-02 · active

- **What it does:** A data and retrieval framework that builds indexes over documents and exposes them as query engines and agent workflows. It works with local LLM and embedding providers through its integration packages.
- **Good at:** Retrieval pipelines over local files, with many ready-made readers and vector store integrations.
- **Weak at:** Broad surface area makes simple tasks verbose, and the split into many integration packages makes version pinning important.
- **What people say:** Threads ask how to pair an open-source embedding model with a different response LLM instead of the default OpenAI embeddings, and why query answers are slow on a small document set. Another asks how to extract the context string used for a response.
- **Links:** [Repo](https://github.com/run-llama/llama_index) · [Home](https://docs.llamaindex.ai/en/stable/)
- **Discussion:** [1](https://stackoverflow.com/questions/76372225) · [2](https://stackoverflow.com/questions/76101760) · [3](https://stackoverflow.com/questions/77015671)
- **Popularity:** 53,122 GitHub stars · licence on record: MIT

### Mastra

**library** · by Mastra · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-09 · active

- **What it does:** A TypeScript framework for agents, workflows and tools. Local-model support was not checked.
- **Good at:** TypeScript-first agent and workflow code for Node applications.
- **Weak at:** Local model setup not verified here; check its provider documentation before relying on it.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://mastra.ai)

### Microsoft Agent Framework

**library** · by Microsoft · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-10 · active

- **What it does:** Microsoft's successor to Semantic Kernel and AutoGen, a Python and .NET SDK for single agents and multi-agent workflows. Local-model support depends on which provider connector is configured; did not check the full provider list.
- **Good at:** Single SDK that brings together the Semantic Kernel and AutoGen lines, with governance features in its documentation.
- **Weak at:** Newer and moving quickly, so APIs may change; check the provider list before assuming a local server is supported.
- **What people say:** One commenter links reports that the Microsoft Agent Framework PyPI package was compromised and says the repository was offline at the time. Others say they would use it because it is open source, or suggest it for orchestrating MCP tools built in C#.
- **Links:** [Repo](https://pypi.org/pypi/agent-framework-core/json) · [Home](https://aka.ms/agent-framework)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50542273) · [2](https://news.ycombinator.com/item?id=47696015) · [3](https://news.ycombinator.com/item?id=49251807)

### OpenAI Agents SDK

**library** · by OpenAI · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-03 · active

- **What it does:** A lightweight agent SDK with handoffs, guardrails and tool use. Its model docs describe setting a default OpenAI-compatible client, so it can point at a local server such as one served by llama.cpp or vLLM.
- **Good at:** Small surface and clear handoff model; works with any OpenAI-compatible endpoint the user configures.
- **Weak at:** Tracing export is built around OpenAI's platform, and did not confirm the local-only tracing setting.
- **What people say:** One 2025 thread reports that tools and subagents stop being called once output_type (structured outputs) is set. Another asks about a 'No existing trace found' error when following the JavaScript SDK tracing guide.
- **Links:** [Repo](https://pypi.org/pypi/openai-agents/json) · [Home](https://openai.github.io/openai-agents-python/)
- **Discussion:** [1](https://stackoverflow.com/questions/79769419) · [2](https://stackoverflow.com/questions/79679844)

### PydanticAI

**library** · by Pydantic · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-05 · active

- **What it does:** An agent framework in which tool arguments and final outputs are validated against Pydantic models. Its model providers include Ollama and OpenAI-compatible endpoints, as listed in its docs.
- **Good at:** Typed tool inputs and outputs, so malformed arguments from a small model are caught at the boundary.
- **Weak at:** Less built-in orchestration than graph-based frameworks; multi-agent patterns are written by hand.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/pydantic/pydantic-ai) · [Home](https://ai.pydantic.dev/)
- **Popularity:** 21,514 GitHub stars · licence on record: MIT

### Qwen-Agent

**library** · by Alibaba (QwenLM) · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-04 · maintained

- **What it does:** Agent framework from the Qwen team with function calling, parallel and multi-step tool calls, MCP cookbooks, retrieval, a code interpreter and a Gradio chat GUI. Documented setups use vLLM for GPU serving and Ollama for local CPU or GPU use.
- **Good at:** Tool calling with Qwen models, including templates for the QwQ and Qwen3 families.
- **Weak at:** The README says the Python code executor is not sandboxed and is meant for local testing only. The latest PyPI release is from February 2026.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/QwenLM/Qwen-Agent) · [Home](https://pypi.org/project/qwen-agent/)

### Semantic Kernel

**library** · by Microsoft · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-03 · maintained

- **What it does:** Microsoft's SDK for adding plugins, planners and memory to model calls in C#, Python and Java. Press coverage says Microsoft will ship bug and security fixes but no new features, with Agent Framework as the path forward.
- **Good at:** Mature plugin and connector model for applications that already use Microsoft tooling.
- **Weak at:** No new feature work is planned, and its newer agent abstractions live in Microsoft Agent Framework.
- **What people say:** One commenter says Semantic Kernel is no longer getting updates because Microsoft has replaced it with Agent Framework.
- **Links:** [Repo](https://pypi.org/pypi/semantic-kernel/json) · [Home](https://learn.microsoft.com/en-us/semantic-kernel/overview/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50448683)

### smolagents

**library** · by Hugging Face · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-12 · active

- **What it does:** A compact library where the agent writes and runs short Python code as its action instead of emitting JSON tool calls. Its docs show local models through Transformers and through Ollama.
- **Good at:** Small, readable code base with direct documented support for local Transformers models and Ollama.
- **Weak at:** Executing model-written code needs a sandbox, and the code-first style can be harder to debug in multi-agent pipelines.
- **What people say:** One commenter who benchmarked several local models says smolagents avoids structured function calling by having the model write code, which helped one model's tool-calling reliability a lot in their tests. Another recommends smolagents as a lightweight option next to heavier frameworks.
- **Links:** [Repo](https://pypi.org/project/smolagents/) · [Home](https://huggingface.co/docs/smolagents/index)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47816239) · [2](https://news.ycombinator.com/item?id=46308757)

### Strands Agents

**library** · by Amazon Web Services · memory need unknown · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** A model-driven SDK in which the model chooses tools and loops until it finishes, with provider integrations that include llama.cpp and Ollama according to its site.
- **Good at:** Short code for a tool-using agent, with local providers documented.
- **Weak at:** Some examples target AWS services, so a fully local setup needs the local provider pages.
- **What people say:** One commenter calls Strands Agents a fantastic solution, describing it as a hands-on harness for people who like tinkering. Another notes that Strands is an AWS product and that AWS uses it internally.
- **Links:** [Repo](https://pypi.org/pypi/strands-agents/json) · [Home](https://strandsagents.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50561966) · [2](https://news.ycombinator.com/item?id=50440676)

### AutoGen (Microsoft)

**library** · by Microsoft · memory need unknown · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-08 · superseded

- **What it does:** Microsoft's multi-agent conversation framework. Press coverage and the project's own notice say it is now in maintenance mode, with Microsoft Agent Framework as the successor.
- **Good at:** Large body of earlier examples and a proven group-chat model.
- **Weak at:** No new features are planned, so new projects should start from Microsoft Agent Framework or AG2.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/pypi/autogen-agentchat/json)

## Where to watch

- <https://docs.langchain.com/oss/python/langgraph/overview>
- <https://docs.llamaindex.ai/en/stable/>
- <https://huggingface.co/docs/smolagents/index>
- <https://ai.pydantic.dev/>
- <https://openai.github.io/openai-agents-python/>
- <https://aka.ms/agent-framework>
