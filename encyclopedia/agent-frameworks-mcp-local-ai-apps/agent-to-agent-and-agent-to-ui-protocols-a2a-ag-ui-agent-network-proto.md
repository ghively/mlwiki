# Agent-to-agent and agent-to-UI protocols (A2A, AG-UI, Agent Network Protocol, Agent Client Protocol)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 16 entries · maturity: moving-fast · researched 2026-12-10*

Defines how agents find each other and exchange tasks (A2A, ACP, ANP, LMOS, AGNTCY), and how agent backends stream events to user interfaces (AG-UI) or to code editors (Agent Client Protocol).

**Uses:** Letting agents built with different frameworks hand tasks to one another; Streaming agent progress, tool calls and approval requests to a chat or web front end; Connecting a local coding agent to an editor such as Zed or a JetBrains IDE; Publishing an agent's capabilities so other agents can discover it; Adding identity and encryption between agents that run on different machines

## State of play

A2A, under the Linux Foundation, has become the most common agent-to-agent specification, and IBM's ACP has been merged into it. AG-UI is the leading open event protocol between an agent backend and a user interface, with SDKs in Python and TypeScript. The Agent Client Protocol from Zed is the editor-to-agent standard and already has SDKs in several languages. ANP, LMOS and AGNTCY's OASF cover identity, routing and schemas, and each has a smaller user base. These protocols operate above the model, so they run on any local model server, but none of the material found confirmed direct support for Ollama, llama.cpp or vLLM by name. MCP connects an agent to tools and data, while these protocols connect agents to each other, to users and to editors.

## What's still missing

No single protocol covers identity, discovery, task exchange and UI events together, and the parts are not yet tested against each other. Licence traps: NLWeb and the IBM ACP SDK have licences that were not confirmed, the Agent Client Protocol Python SDK lists no licence, and ANP sources disagree between Apache-2.0 and MIT. Agent Name Service is a proposal and an Internet-Draft, with no confirmed code release.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [@a2a-js/sdk (A2A JavaScript SDK)](#a2a-jssdk-a2a-javascript-sdk) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [@ag-ui/core (AG-UI TypeScript definitions)](#ag-uicore-ag-ui-typescript-definitions) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [@agentclientprotocol/sdk (ACP TypeScript SDK)](#agentclientprotocolsdk-acp-typescript-sdk) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [a2a-sdk (A2A Python SDK)](#a2a-sdk-a2a-python-sdk) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 (per the Linux Foundation project announcement; the PyPI licence field is empty) | active |
| [A2UI (Google agent-to-UI protocol)](#a2ui-google-agent-to-ui-protocol) | library | ? | ? | cpu | Apache-2.0 (per the Google Developers Blog post) | active |
| [AG-UI protocol (ag-ui-protocol Python SDK)](#ag-ui-protocol-ag-ui-protocol-python-sdk) | library | 0.1 GB | ≤16 GB | cpu | MIT (per the project's npm package and summary) | active |
| [Agent Client Protocol (ACP, Zed Industries)](#agent-client-protocol-acp-zed-industries) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 (per the TypeScript SDK's npm licence; the specification repository was not opened) | active |
| [Agent Network Protocol (ANP) SDK, AgentConnect (anp)](#agent-network-protocol-anp-sdk-agentconnect-anp) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 (per the PyPI metadata; the project's own summary says MIT, so check the repository) | active |
| [agent-client-protocol (ACP Python SDK)](#agent-client-protocol-acp-python-sdk) | library | 0.1 GB | ≤16 GB | cpu | unknown (PyPI licence field empty) | active |
| [Agent2Agent (A2A) protocol](#agent2agent-a2a-protocol) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Eclipse LMOS (LMOS Protocol and platform)](#eclipse-lmos-lmos-protocol-and-platform) | library | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [NLWeb (Natural Language Web)](#nlweb-natural-language-web) | tool-app | 0.1 GB | ≤16 GB | cpu | unknown (licence not confirmed from the repository) | maintained |
| [Open Agent Specification (Agent Spec, pyagentspec)](#open-agent-specification-agent-spec-pyagentspec) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 OR UPL-1.0 (per PyPI) | active |
| [Open Agentic Schema Framework (OASF, AGNTCY)](#open-agentic-schema-framework-oasf-agntcy) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 (per the AGNTCY documentation summary) | maintained |
| [uAgents (Fetch.ai)](#uagents-fetchai) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 (per PyPI) | active |
| [Agent Communication Protocol (ACP, IBM Research)](#agent-communication-protocol-acp-ibm-research) | library | 0.1 GB | ≤16 GB | cpu | unknown | superseded |

## Entries

### @a2a-js/sdk (A2A JavaScript SDK)

**library** · by A2A project · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** TypeScript and JavaScript server and client library for A2A agents.
- **Good at:** Same protocol surface as the Python SDK, so mixed-language agent teams can talk to each other.
- **Weak at:** Smaller community footprint than the Python package in what the public registry shows.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://registry.npmjs.org/@a2a-js/sdk)

### @ag-ui/core (AG-UI TypeScript definitions)

**library** · by CopilotKit · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2025-04 · active

- **What it does:** TypeScript type definitions and runtime schemas for AG-UI events, used by front ends and agent servers written in JavaScript or TypeScript.
- **Good at:** Lets a React or other web front end consume an agent's event stream with typed events.
- **Weak at:** Covers the event schema only; a UI client and an agent server still have to be written or chosen separately.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://registry.npmjs.org/@ag-ui/core)

### @agentclientprotocol/sdk (ACP TypeScript SDK)

**library** · by Agent Client Protocol project · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-10 · active

- **What it does:** TypeScript SDK for the Agent Client Protocol, for building either the editor side or the agent side.
- **Good at:** Permissive licence and a frequently updated package.
- **Weak at:** Editor-side integration is the common use; the agent side still needs a model backend chosen by the developer.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://registry.npmjs.org/@agentclientprotocol/sdk)

### a2a-sdk (A2A Python SDK)

**library** · by A2A project · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (per the Linux Foundation project announcement; the PyPI licence field is empty) · released 2025-05 · active

- **What it does:** Python server and client library for the A2A protocol, so a local agent can expose an A2A endpoint or call remote A2A agents.
- **Good at:** Runs fully on a laptop, no hosted service needed; maintained alongside the specification.
- **Weak at:** Licence shown on the package page is blank, so check the repository before redistributing. Local model use is not part of the SDK itself.
- **What people say:** One commenter tracks the SDK's download counts and says they trail MCP's by a wide margin, though enterprises tend to make agents A2A compatible to use them on orchestration platforms.
- **Links:** [Home](https://pypi.org/project/a2a-sdk/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48593380)

### A2UI (Google agent-to-UI protocol)

**library** · by Google · memory need unknown · runs on cpu · licence: Apache-2.0 (per the Google Developers Blog post) · released 2025-12 · active

- **What it does:** Declarative format in which an agent sends JSON that describes a user interface, and the client draws it from a pre-approved component catalogue rather than running code supplied by the agent.
- **Good at:** The client only renders components it already trusts, so the agent does not ship executable UI code.
- **Weak at:** A format, not a runtime. The launch post describes format v0.8, and the sources read do not settle the current release status, so check the project's own release notes before relying on a version.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://developers.googleblog.com/introducing-a2ui-an-open-project-for-agent-driven-interfaces/)

### AG-UI protocol (ag-ui-protocol Python SDK)

**library** · by CopilotKit · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT (per the project's npm package and summary) · released 2025-04 · active

- **What it does:** Event-stream protocol between an agent backend and a user interface: text, tool calls, state changes and requests for human input are sent as one ordered JSON event sequence over HTTP.
- **Good at:** Framework-agnostic: the event stream can sit in front of different agent frameworks, and it is designed to work alongside MCP and A2A.
- **Weak at:** It is a transport for UI events, not a model runner. The Python package listing has no description or licence field of its own.
- **What people say:** One commenter has built a React implementation of the protocol, and says another team's solution looks more polished.
- **Links:** [Home](https://pypi.org/project/ag-ui-protocol/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45501938)

### Agent Client Protocol (ACP, Zed Industries)

**library** · by Zed Industries · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (per the TypeScript SDK's npm licence; the specification repository was not opened) · released 2025-08 · active

- **What it does:** Standard for an editor to start and talk to a coding agent as a subprocess, using JSON-RPC 2.0 over stdin and stdout. Editors such as Zed and JetBrains IDEs support it.
- **Good at:** Lets one coding agent work in several editors without custom plugins; it sits beside MCP, which connects agents to tools.
- **Weak at:** Remote transports were still in development in the material found. Not every local coding harness implements it yet.
- **What people say:** One commenter is glad to see a coding-agent product support it, and another suggests it as a way to support more agent harnesses. A third says editor extensions use ACP servers from its registry, since VS Code cannot easily run Go-based extensions.
- **Links:** [Home](https://zed.dev/acp)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50785599) · [2](https://news.ycombinator.com/item?id=50753047) · [3](https://news.ycombinator.com/item?id=49955561)

### Agent Network Protocol (ANP) SDK, AgentConnect (anp)

**library** · by ANP open-source community · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (per the PyPI metadata; the project's own summary says MIT, so check the repository) · released 2025-10 · active

- **What it does:** SDK for agent-to-agent communication with DID-based identity (DID WBA authentication), end-to-end encrypted messages and LLM-assisted negotiation of the protocol to use.
- **Good at:** Covers identity and encryption, which A2A and MCP leave to implementers; a Rust crate exists too.
- **Weak at:** Small adoption visible from the package listing. The licence statement conflicts between sources.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/html/2508.00007v1) · [Home](https://pypi.org/project/anp/)

### agent-client-protocol (ACP Python SDK)

**library** · by Agent Client Protocol project · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: unknown (PyPI licence field empty) · released 2025-09 · active

- **What it does:** Python implementation of the Agent Client Protocol with Pydantic models and asyncio, for writing an ACP agent or an ACP editor client in Python.
- **Good at:** Gives a Python agent a standards-based way to appear inside ACP editors.
- **Weak at:** Licence is not stated on the package page, so confirm before reuse.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/agent-client-protocol/)

### Agent2Agent (A2A) protocol

**library** · by Linux Foundation A2A project (contributed by Google) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-06 · active

- **What it does:** Open specification for agents to discover each other, exchange tasks and stream results over HTTP, using agent cards that describe capabilities.
- **Good at:** Neutral governance under the Linux Foundation and wide adoption by cloud platforms; IBM ACP merged into it.
- **Weak at:** A specification, not a runtime: you still choose an agent framework and a model server. Security and identity details depend on each implementation.
- **What people say:** One commenter maintains a curated list of A2A resources and says the protocol is new, with resources scattered and production examples and monitoring tools lacking.
- **Links:** [Home](https://a2a-protocol.org/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44182096)

### Eclipse LMOS (LMOS Protocol and platform)

**library** · by Eclipse Foundation · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-05 · maintained

- **What it does:** Protocol and reference platform for publishing, discovering and routing to agents across organisations, built on the W3C Web of Things architecture and transport-agnostic (HTTP, MQTT, AMQP).
- **Good at:** Explicit routing layer and an agent registry; Kotlin framework for building agents.
- **Weak at:** Project is in incubation and is not a W3C standard. The platform leans on Kubernetes and the JVM.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://eclipse.dev/lmos/docs/lmos_protocol/introduction/)

### NLWeb (Natural Language Web)

**tool-app** · by Microsoft · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: unknown (licence not confirmed from the repository) · released 2025-05 · maintained

- **What it does:** Open protocols and tools that let a website answer natural-language questions about its own content, using schema.org and RSS data, with each instance also acting as an MCP server.
- **Good at:** Turns existing structured site data into an agent-queryable endpoint, usable by humans and by agents.
- **Weak at:** Current implementations are tied closely to specific cloud model stacks, according to a critical commentary. Licence must be checked before use.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://news.microsoft.com/source/features/company-news/introducing-nlweb-bringing-conversational-interfaces-directly-to-the-web/)

### Open Agent Specification (Agent Spec, pyagentspec)

**library** · by Oracle · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 OR UPL-1.0 (per PyPI) · released 2025-10 · active

- **What it does:** Declarative configuration language for agents and workflows, comparable in intent to ONNX for models, with a Python SDK for building and validating definitions.
- **Good at:** Lets one agent definition run on more than one framework through runtime adapters.
- **Weak at:** It describes agents rather than defining how agents talk over the network, so it complements A2A rather than replacing it.
- **What people say:** No community discussion linked yet.
- **Links:** [Paper](https://arxiv.org/html/2510.04173v2) · [Home](https://pypi.org/project/pyagentspec/)

### Open Agentic Schema Framework (OASF, AGNTCY)

**library** · by AGNTCY (Cisco Outshift) · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (per the AGNTCY documentation summary) · released unknown · maintained

- **What it does:** Standard data models and schemas for describing agents and validating the records exchanged between them, with a companion SDK for validation, translation and decoding.
- **Good at:** Schema layer that can be used with A2A and MCP descriptions; runs as a Docker or Go tool locally.
- **Weak at:** Release date and maintenance pace were not confirmed. A hosted schema server is also offered.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.agntcy.org/oasf/open-agentic-schema-framework/)

### uAgents (Fetch.ai)

**library** · by Fetch.ai · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 (per PyPI) · released 2022-12 · active

- **What it does:** Python framework for running agents locally that exchange messages through an open agent-chat protocol and can register with the Agentverse discovery service.
- **Good at:** Runs on a local machine, server or cloud; protocol messages are defined in code.
- **Weak at:** Discovery and hosting depend on Agentverse for many features. The protocol is specific to this framework.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/uagents/)

### Agent Communication Protocol (ACP, IBM Research)

**library** · by IBM Research and BeeAI · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: unknown · released 2025-03 · superseded

- **What it does:** REST-based protocol for agents built with different frameworks to talk to one another, launched by IBM Research for the BeeAI platform.
- **Good at:** Early open attempt at agent interoperability; its migration guide points existing users to A2A.
- **Weak at:** Active development has wound down and the work moved into A2A under the Linux Foundation. Do not start new projects on it.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://research.ibm.com/projects/agent-communication-protocol)

## Where to watch

- <https://a2a-protocol.org/>
- <https://zed.dev/acp>
- <https://arxiv.org/html/2508.00007v1>
- <https://datatracker.ietf.org/doc/html/draft-narajala-courtney-ansv2>
- <https://datatracker.ietf.org/doc/html/draft-cui-ai-agent-discovery-invocation-01>
- agents.json (Wildcard), an early API-description specification with no confirmed licence
