# Multi-agent orchestration frameworks (supervisor, swarm, handoffs, group chat: LangGraph, CrewAI, AutoGen/AG2, OpenAI Agents SDK, CAMEL, MetaGPT)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-10*

Frameworks that coordinate several LLM agents through a supervisor, a handoff chain, a shared group chat, a role-played document pipeline or a graph of nodes.

**Uses:** Split one job across specialist agents such as researcher, coder and reviewer; Route each user request to the right specialist; Run a fixed pipeline with defined hand-offs of documents; Let agents debate or review each other's output in a group chat; Build a deterministic workflow with a few LLM steps inside

## State of play

Coordination styles have settled into a few families: a supervisor that delegates, handoffs where one agent passes control to another, group chat with a speaker selector, role-played standard procedures, and small graphs of nodes. The biggest recent change is that Microsoft has put AutoGen into maintenance mode and named Microsoft Agent Framework as its successor, so the AutoGen entry is now superseded and AG2 is the community continuation. OpenAI's Agents SDK, Google ADK, AWS Strands and Agno each ship their own team modes, and most of them reach local servers through LiteLLM or an Ollama provider, though the Ollama route was confirmed in the docs for only some of them when checked. Several frameworks are thin wrappers over one or two LLM calls per step, so the choice of coordination style matters more for cost and latency than the framework itself. ChatDev, a software-company simulation related to MetaGPT, was not researched because its current licence could not be confirmed. Most packages in this area are permissive (MIT or Apache-2.0), but several do not state a licence in PyPI metadata.

## What's still missing

Few entries have verified local-model results: confirmed for Google ADK (model docs list Ollama and LiteLLM) and Strands (provider list lists Ollama and llama.cpp), and reported only from search results for Langroid, MetaGPT and AWS Agent Squad. Licences not stated in PyPI metadata: CrewAI (MIT taken from a repository badge in search results), PocketFlow (check its LICENSE file). ChatDev 2.0 licence is unconfirmed. Several official doc sites (CrewAI, CAMEL, Agno, Swarms, BeeAI, the GitHub repositories) refused curl from this environment, so their features are described from search results and package metadata only. No benchmark numbers or coordination latencies are recorded here.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [AG2 (community continuation of AutoGen)](#ag2-community-continuation-of-autogen) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Agno (teams)](#agno-teams) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [AWS Agent Squad](#aws-agent-squad) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [CAMEL](#camel) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [CrewAI](#crewai) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Google Agent Development Kit (ADK)](#google-agent-development-kit-adk) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [LangGraph](#langgraph) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [LangGraph supervisor and swarm libraries](#langgraph-supervisor-and-swarm-libraries) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | maintained |
| [Langroid](#langroid) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [Microsoft Agent Framework](#microsoft-agent-framework) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [OpenAI Agents SDK](#openai-agents-sdk) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | active |
| [PocketFlow](#pocketflow) | library | 0.1 GB | ≤16 GB | cpu, nvidia, amd, apple | not stated on PyPI (check the repository LICENSE) | maintained |
| [Strands Agents (Graph and Swarm)](#strands-agents-graph-and-swarm) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [Swarms](#swarms) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | Apache-2.0 | active |
| [AutoGen (Microsoft)](#autogen-microsoft) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | superseded |
| [MetaGPT](#metagpt) | library | 0.5 GB | ≤16 GB | cpu, nvidia, amd, apple | MIT | stale |

## Entries

### AG2 (community continuation of AutoGen)

**library** · by AG2 project (ag2ai) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-11 · active

- **What it does:** Programming framework for conversable agents; its group chat feature has a manager that picks the next speaker among several agents and shares one message thread.
- **Good at:** Group chat with speaker selection is the most direct multi-agent conversation pattern in this list; active release cadence in late 2026.
- **Weak at:** Governance and API lineage are a fork of the AutoGen code base, so migration guides and naming differ from Microsoft's successor; speaker selection costs extra model calls.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/ag2ai/ag2) · [Home](https://docs.ag2.ai/latest/)

### Agno (teams)

**library** · by Agno · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2024-12 · active

- **What it does:** Agent framework whose teams run in one of four modes: coordinate (leader delegates and merges), route (leader picks one specialist and returns its reply), broadcast, and tasks.
- **Good at:** Mode choice is explicit, and route mode skips the synthesis call to save model calls.
- **Weak at:** Local-model setup on Ollama was not confirmed; mode behaviour is taken from its changelog and docs search results.
- **What people say:** One thread reports that an Agno agent returns correct Unix timestamps but wrong dd-mm-yyyy dates when using YFinanceTools. Another asks why a PDFUrlKnowledgeBase with LanceDB fails.
- **Links:** [Repo](https://github.com/agno-agi/agno) · [Home](https://pypi.org/project/agno/)
- **Discussion:** [1](https://stackoverflow.com/questions/79441522) · [2](https://stackoverflow.com/questions/79482125)

### AWS Agent Squad

**library** · by AWS Labs, now maintained at 2fastlabs · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** Orchestrator that sends each user message to one specialist agent chosen by a classifier, keeping conversation history per user; the classifier can be an LLM or a custom class.
- **Good at:** Routing (one agent per turn) is simple and cheap to reason about; classifier is pluggable, so a local model can do intent classification.
- **Weak at:** Routing is not group chat or a shared plan; the AWS cookbook page for an Ollama classifier returned not found, so the local setup is only reported by a search result and not confirmed.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/2fastlabs/agent-squad) · [Home](https://2fastlabs.github.io/agent-squad/general/how-it-works)

### CAMEL

**library** · by CAMEL-AI · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-12 · active

- **What it does:** Communicative agent framework built around role-playing between two or more agents with an inception prompt, used for society simulation and task-solving; the OWL project builds web and tool-using agents on it.
- **Good at:** Role-playing and society simulation are the original focus, so the coordination is explicit about roles and turns; wide research use.
- **Weak at:** Role-play dialogue needs careful prompting and can drift; the docs site refused curl here, so features were checked only through the package metadata.
- **What people say:** One commenter reports building a desktop app with CAMEL as its multi-agent framework. Another shares a Colab demo in which CAMEL's role-playing agents plan travel.
- **Links:** [Repo](https://github.com/camel-ai/camel) · [Home](https://www.camel-ai.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44736135) · [2](https://news.ycombinator.com/item?id=42851312)

### CrewAI

**library** · by CrewAI Inc. · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-11 · active

- **What it does:** Framework for role-based agent crews that collaborate on tasks, plus Flows, an event-driven layer for deterministic control around the crews.
- **Good at:** Easy role and task definitions for team-style agents; Crews and Flows can be combined so the deterministic parts stay in code.
- **Weak at:** Licence is not in PyPI metadata (MIT taken from the repository badge in a search result, not checked on the repository itself); the API has changed between versions, and the official docs site refused curl here.
- **What people say:** One commenter reports that CrewAI can run a tool up to three times for one action when retries occur, and points to an open issue on the topic.
- **Links:** [Repo](https://github.com/crewAIInc/crewAI) · [Home](https://pypi.org/project/crewai/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50723915)

### Google Agent Development Kit (ADK)

**library** · by Google · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-03 · active

- **What it does:** Agent framework in which agents form a tree: a parent agent holds sub-agents and transfers control to one of them by matching their descriptions; agents can also be wrapped as tools for another agent.
- **Good at:** Clear hierarchy and two patterns, transfer to a sub-agent or agent-as-tool; model-agnostic with an Ollama and LiteLLM route listed in its model docs.
- **Weak at:** Optimised for Gemini; routing depends on well-written sub-agent descriptions; the tree is hierarchical, not a peer group chat.
- **What people say:** One commenter says it is fun to play with, open source, and works with both cloud-hosted and locally run models.
- **Links:** [Repo](https://github.com/google/adk-python) · [Home](https://google.github.io/adk-docs/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45846425)

### LangGraph

**library** · by LangChain · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2024-01 · active

- **What it does:** Graph runtime for stateful, multi-actor LLM applications where nodes are agents or functions and edges, including conditional ones, decide control flow; multi-agent patterns are built on top of it.
- **Good at:** Explicit state and routing that the developer owns; checkpointing and persistence for long-running agent threads; the same graph can host supervisor, swarm or hand-written topologies.
- **Weak at:** Lower-level than the prebuilt libraries, so more code to write; tied to the LangChain ecosystem; the docs now favour building the supervisor pattern directly with tools for most cases.
- **What people say:** Users report that Llama 3.2 served through Ollama returns only tool-call output once tools are bound in LangGraph, and ask how to raise the recursion limit and how to stream LLM tokens from a custom node. One thread reports a Mermaid render timeout for a node named 'A'.
- **Links:** [Repo](https://github.com/langchain-ai/langgraph) · [Home](https://docs.langchain.com/oss/python/multi-agent)
- **Discussion:** [1](https://stackoverflow.com/questions/79110089) · [2](https://stackoverflow.com/questions/78337975) · [3](https://stackoverflow.com/questions/78354163) · [4](https://stackoverflow.com/questions/79575640)

### LangGraph supervisor and swarm libraries

**library** · by LangChain · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-02 · maintained

- **What it does:** Two prebuilt multi-agent libraries on LangGraph: langgraph-supervisor, where a central LLM delegates to worker agents through generated handoff tools, and langgraph-swarm, where agents hand control to each other and the last active agent is remembered between turns.
- **Good at:** Supervisor gives one place to see and steer delegation; swarm avoids a central router and resumes the right agent in a later turn when a checkpointer is set.
- **Weak at:** Without a checkpointer the swarm loses history and the active-agent context between turns; the supervisor library's last release was in late 2025 and the docs recommend tool-based supervisors for most uses.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/langchain-ai/langgraph-supervisor-py) · [Home](https://pypi.org/project/langgraph-supervisor/)

### Langroid

**library** · by Langroid project · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-07 · active

- **What it does:** Multi-agent programming framework built on ChatAgent and Task objects; a task can add sub-tasks, and a parent passes messages it cannot answer to its helpers.
- **Good at:** Hierarchical delegation with a simple fail-over rule; documented ollama/ model strings for local servers in its docs.
- **Weak at:** Delegation is a tree of tasks rather than a shared conversation; the public docs quick start is the main source here and the fuller API was not re-checked.
- **What people say:** One commenter reports integrating Langroid with Chainlit for a chat web app, and says Chainlit works much better than Streamlit for that purpose.
- **Links:** [Home](https://langroid.github.io/langroid/quick-start/multi-agent-task-delegation)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40595922)

### Microsoft Agent Framework

**library** · by Microsoft · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-10 · active

- **What it does:** Microsoft's successor to AutoGen and Semantic Kernel for building agents and multi-agent workflows in Python and .NET.
- **Good at:** Official successor with a migration guide from AutoGen; ships as a core package with optional integrations.
- **Weak at:** Young compared with the older frameworks; local model setup was not checked.
- **What people say:** One commenter links reports that the Microsoft Agent Framework PyPI package was compromised and says the repository was offline at the time. Others say they would use it because it is open source, or suggest it for orchestrating MCP tools built in C#.
- **Links:** [Repo](https://github.com/microsoft/agent-framework) · [Home](https://aka.ms/agent-framework)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50542273) · [2](https://news.ycombinator.com/item?id=47696015) · [3](https://news.ycombinator.com/item?id=49251807)

### OpenAI Agents SDK

**library** · by OpenAI · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2025-03 · active

- **What it does:** Lightweight Python SDK whose main multi-agent primitive is the handoff: one agent transfers the conversation to another, and a loop runs until the task is complete.
- **Good at:** Very small set of concepts (agents, handoffs, guardrails, tools); handoff filters control what context the next agent receives.
- **Weak at:** Ollama support is not confirmed in the docs opened; the docs list third-party adapters such as LiteLLM and an any-LLM adapter, which are the route to local servers; handoffs are a chain, not a shared group chat.
- **What people say:** One 2025 thread reports that tools and subagents stop being called once output_type (structured outputs) is set. Another asks about a 'No existing trace found' error when following the JavaScript SDK tracing guide.
- **Links:** [Repo](https://github.com/openai/openai-agents-python) · [Home](https://openai.github.io/openai-agents-python/)
- **Discussion:** [1](https://stackoverflow.com/questions/79769419) · [2](https://stackoverflow.com/questions/79679844)

### PocketFlow

**library** · by The Pocket · needs about 0.1 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: not stated on PyPI (check the repository LICENSE) · released 2025-01 · maintained

- **What it does:** Minimal graph framework in about 100 lines: nodes return an action string and the flow uses it to pick the next node; a flow can be nested as a node, and batch and async execution are supported.
- **Good at:** Tiny and dependency-free, so the orchestration logic is fully visible; the same pattern is ported to Go, Rust and PHP.
- **Weak at:** No built-in agent team abstractions; the licence is not stated in PyPI metadata; the last PyPI release is from July 2025.
- **What people say:** One commenter says they tried several frameworks, settled on PocketFlow and have not needed another, citing its simple API and mental model that the team can pick up easily. Another uses Claude to write PocketFlow agents.
- **Links:** [Repo](https://github.com/The-Pocket/PocketFlow) · [Home](https://pypi.org/project/pocketflow/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46015495) · [2](https://news.ycombinator.com/item?id=45976894)

### Strands Agents (Graph and Swarm)

**library** · by AWS · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2025-05 · active

- **What it does:** Model-driven agent SDK with multi-agent patterns: a Graph with defined edges and conditions, a Swarm where agents hand off through a shared context, and agents used as tools; patterns can be nested.
- **Good at:** Offers both fixed-order graphs and dynamic swarms in one SDK; the provider list in its docs includes Ollama and llama.cpp.
- **Weak at:** Graph and swarm APIs differ between the 1.0 announcement and community posts, so check the current docs; the sources used here were partly secondary.
- **What people say:** One commenter who compared Strands with another agent harness calls Strands a fantastic solution. They describe it as a hands-on harness for people comfortable with setup, noting its evals need configuration, while trading control for simplicity.
- **Links:** [Repo](https://github.com/strands-agents/harness-sdk) · [Home](https://strandsagents.com)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50561966)

### Swarms

**library** · by Kye Gomez (kyegomez) · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: Apache-2.0 · released 2023-06 · active

- **What it does:** Python framework described on PyPI as multi-agent orchestration for building agents, workflows and swarms over any LLM.
- **Good at:** Wide scope and frequent releases; Apache-2.0 licence.
- **Weak at:** Only the PyPI summary and metadata were checked; the documentation site refused curl, so the exact coordination styles and local-model support are not verified here.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/kyegomez/swarms) · [Home](https://pypi.org/project/swarms/)

### AutoGen (Microsoft)

**library** · by Microsoft · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-08 · superseded

- **What it does:** Original Microsoft multi-agent conversation framework with group chat and agent-to-agent messaging; Microsoft has moved it to maintenance mode.
- **Good at:** Large body of examples and academic use; the group chat pattern it popularised is still the reference for conversation-style teams.
- **Weak at:** Receives only bug and security fixes; the official repository points new users to Microsoft Agent Framework; the last PyPI release of the legacy package is from mid 2025.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/microsoft/autogen) · [Home](https://pypi.org/project/pyautogen/)

### MetaGPT

**library** · by DeepWisdom / geekan · needs about 0.5 GB of memory (estimate) · runs on cpu, nvidia, amd, apple · licence: MIT · released 2023-07 · stale

- **What it does:** Multi-agent framework that simulates a software company: product manager, architect, engineer and reviewer roles follow standard operating procedures and pass structured documents to each other.
- **Good at:** Fixed document pipeline (requirements, design, code) makes the flow predictable; the paper describes the design rationale.
- **Weak at:** Last PyPI release is from March 2025; output quality depends heavily on the model; the paper is licensed CC BY 4.0, not the code licence.
- **What people say:** One commenter, questioning an article that lists tools, says MetaGPT does not appear to be compatible with Claude Code at all.
- **Links:** [Repo](https://github.com/geekan/MetaGPT) · [Paper](https://arxiv.org/html/2308.00352v7) · [Home](https://pypi.org/project/metagpt/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45157918)

## Where to watch

- <https://aka.ms/agent-framework>
- <https://docs.langchain.com/oss/python/multi-agent>
- <https://docs.ag2.ai/latest/>
- <https://google.github.io/adk-docs/>
- <https://strandsagents.com>
- <https://openai.github.io/openai-agents-python/>
