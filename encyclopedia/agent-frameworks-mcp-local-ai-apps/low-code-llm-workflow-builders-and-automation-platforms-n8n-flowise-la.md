# Low-code LLM workflow builders and automation platforms (n8n, Flowise, Langflow, Dify, Node-RED)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 11 entries · maturity: moving-fast · researched 2026-12-10*

Tools that let people chain language-model calls, data sources and integrations into visual or declarative flows, which can run on one machine.

**Uses:** Routing an incoming message through a local model and a web lookup; Scheduled summaries of local files sent to a local model; Exposing a visual flow as an MCP tool for another agent; Event-driven automations that call a local Ollama server; Internal RAG chatbots with a document store

## State of play

Several mature platforms now run fully on one machine with a local model server such as Ollama or llama.cpp, typically in Docker. n8n, Flowise, Langflow and Dify cover the LLM-first case, and Node-RED, Windmill and Kestra cover general automation with model steps added. Most publish a visual editor, so flows can be shared as files. Release cadence is fast, and flows made in one version often need edits after an upgrade. Several projects pair a fair-code or source-available licence with a paid enterprise tier, so the open core and the licence need checking for each use.

## What's still missing

Few of these tools set resource limits for local models, so the model server must be sized separately. Fair-code and modified-Apache terms (n8n, Dify) restrict some hosted or multi-tenant uses. Testing and version pinning of flows are weak in most tools, and exporting flows between platforms is not supported.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Activepieces](#activepieces) | tool-app | ? | ? | cpu, apple | MIT (core; enterprise features need a licence key) | maintained |
| [Dify](#dify) | tool-app | ? | ? | cpu, apple | Modified Apache-2.0 (Dify licence: running the web frontend as a multi-tenant service needs a commercial licence) | maintained |
| [Flowise](#flowise) | tool-app | ? | ? | cpu, apple | Apache-2.0 (as stated by the project; the npm package points to a LICENSE.md file) | active |
| [Kestra](#kestra) | tool-app | ? | ? | cpu | Apache-2.0 | active |
| [Langflow](#langflow) | tool-app | ? | ? | cpu, apple | MIT | active |
| [n8n](#n8n) | tool-app | ? | ? | cpu, apple | Sustainable Use License (fair-code) | active |
| [Node-RED](#node-red) | tool-app | ? | ? | cpu, apple | Apache-2.0 | active |
| [node-red-contrib-ollama](#node-red-contrib-ollama) | library | ? | ? | cpu, apple | MIT | maintained |
| [Sim Studio (Sim)](#sim-studio-sim) | tool-app | ? | ? | cpu, apple | Apache-2.0 (per the simstudio npm package; core licence not confirmed on a fetched page) | maintained |
| [Windmill](#windmill) | tool-app | ? | ? | cpu, apple | Open-source core (AGPL-3.0 per upstream; not confirmed on a fetched page); windmill-cli is Apache-2.0 | active |
| [Rivet (Ironclad)](#rivet-ironclad) | tool-app | ? | ? | cpu, apple | MIT | stale |

## Entries

### Activepieces

**tool-app** · by Activepieces · memory need unknown · runs on cpu, apple · licence: MIT (core; enterprise features need a licence key) · released unknown · maintained

- **What it does:** Open-source automation platform with a visual flow builder, AI agent steps and an installer script, self-hosted with Docker or Kubernetes.
- **Good at:** Quick self-hosted install with a Docker option; a flow builder that mixes SaaS connectors and code.
- **Weak at:** Some features sit behind a licence key, so a fully open setup has limits. Local model support depends on the model server configured in the flow.
- **What people say:** Commenters compare Activepieces with Zapier and n8n. One notes it is MIT-licensed where n8n is fair-code, and another says it targets the same users as Zapier. A third points to its generous free tier.
- **Links:** [Home](https://www.activepieces.com/docs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37274905) · [2](https://news.ycombinator.com/item?id=34728798) · [3](https://news.ycombinator.com/item?id=34724181)

### Dify

**tool-app** · by LangGenius · memory need unknown · runs on cpu, apple · licence: Modified Apache-2.0 (Dify licence: running the web frontend as a multi-tenant service needs a commercial licence) · released 2023-05 · maintained

- **What it does:** Self-hosted app platform for LLM apps, agents and RAG pipelines, with a visual workflow editor, a model-provider layer and an API for each app. The Community Edition is deployed with Docker Compose.
- **Good at:** A full stack in one deployment: workflows, knowledge base, API and a team admin UI.
- **Weak at:** The licence is not OSI-approved open source, and the project describes it as source-available with conditions. The full Docker stack is heavy for a laptop, and it needs several supporting services running.
- **What people say:** A Dify developer says teams use it to prototype quickly and that non-technical colleagues help with knowledge-base imports and no-code workflow apps. This comes from the maintainer side, not an independent user.
- **Links:** [Repo](https://github.com/langgenius/dify) · [Home](https://docs.dify.ai/en/getting-started/install-self-hosted/docker-compose)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40127971)

### Flowise

**tool-app** · by FlowiseAI · memory need unknown · runs on cpu, apple · licence: Apache-2.0 (as stated by the project; the npm package points to a LICENSE.md file) · released 2023-04 · active

- **What it does:** Drag-and-drop builder for LLM chains and agents, served as a Node.js web app that starts with one npm command. Its component library includes a ChatOllama chat-model node for local models.
- **Good at:** Quick prototyping of retrieval and agent flows on one machine; a documented ChatOllama node; running fully offline with local models and vector stores.
- **Weak at:** Complex flows become hard to read on a large canvas; the project's own component names change between major versions, so older flows can need edits.
- **What people say:** One commenter recommends Flowise, alongside n8n, for quickly building AI experiments with little code. Others argue that visual builders matter less as coding agents take over, and one notes Flowise was acquired by Workday.
- **Links:** [Repo](https://github.com/FlowiseAI/Flowise) · [Home](https://docs.flowiseai.com/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40845450) · [2](https://news.ycombinator.com/item?id=49179819)

### Kestra

**tool-app** · by Kestra Technologies · memory need unknown · runs on cpu · licence: Apache-2.0 · released 2023-01 · active

- **What it does:** Declarative orchestration engine for data, AI and infrastructure pipelines, defined as YAML and run on a JVM with Docker, VM or JAR installs.
- **Good at:** Scheduled and event-triggered pipelines that include model calls; auditable YAML flows.
- **Weak at:** Not chat-first; building an LLM app means writing YAML steps. The JVM and the database add overhead on a small machine.
- **What people say:** Commenters place Kestra as a data-pipeline orchestrator, distinct from Temporal, which suits business-process events. One says its declarative YAML approach was chosen over Python-based tools such as Dagster and Prefect, and points to a company case study.
- **Links:** [Repo](https://github.com/kestra-io/kestra) · [Home](https://kestra.io/docs/installation)
- **Discussion:** [1](https://news.ycombinator.com/item?id=30815196) · [2](https://news.ycombinator.com/item?id=30794293)

### Langflow

**tool-app** · by Langflow project (langflow-ai) · memory need unknown · runs on cpu, apple · licence: MIT · released 2023-03 · active

- **What it does:** Python visual framework for building LLM apps as component graphs. Each flow can also be exposed as an MCP server, and it can connect to external MCP servers as a client.
- **Good at:** Exposing a visual flow as a tool for other agents over MCP; running locally with a single uv command; Python extensibility.
- **Weak at:** Release cadence is fast, so flows and components can break between versions; the Python dependency tree is large for a small machine.
- **What people say:** Users ask how to authenticate a Vertex AI model, with one thread reporting an 'Unable to authenticate' error, and whether custom Python modules can be used in the hosted version, which cannot install them. Other threads report a basic chat flow stuck at 'thinking' and vectors that are not stored in Weaviate.
- **Links:** [Repo](https://github.com/langflow-ai/langflow) · [Home](https://docs.langflow.org/)
- **Discussion:** [1](https://stackoverflow.com/questions/78663098) · [2](https://stackoverflow.com/questions/79185191) · [3](https://stackoverflow.com/questions/76848383) · [4](https://stackoverflow.com/questions/78672027)

### n8n

**tool-app** · by n8n GmbH · memory need unknown · runs on cpu, apple · licence: Sustainable Use License (fair-code) · released 2019-04 · active

- **What it does:** Node-based workflow automation with a large library of service integrations, a code node for custom logic, and LLM and agent nodes. It can be self-hosted with Docker and paired with a model server such as Ollama.
- **Good at:** Wiring business apps, webhooks and schedules into flows; mixing no-code nodes with short scripts; keeping data on the host it runs on.
- **Weak at:** The fair-code licence limits offering it as a paid hosted service, so it is not plain open source. Model serving is a separate process, so the flow engine alone does not make a local model run.
- **What people say:** One thread reports that n8n's Microsoft nodes still show 'Need admin approval' after admin consent, and another asks why the LinkedIn rw_organization_admin scope is unavailable for OAuth. Other questions ask about deploying n8n to Heroku and about a custom node's credential test function.
- **Links:** [Home](https://docs.n8n.io/)
- **Discussion:** [1](https://stackoverflow.com/questions/79746586) · [2](https://stackoverflow.com/questions/79476435) · [3](https://stackoverflow.com/questions/61228036) · [4](https://stackoverflow.com/questions/75109822)

### Node-RED

**tool-app** · by OpenJS Foundation · memory need unknown · runs on cpu, apple · licence: Apache-2.0 · released 2013-09 · active

- **What it does:** Browser-based flow editor for event-driven wiring of nodes. It has a large public library of community nodes, and AI nodes can be added as ordinary packages.
- **Good at:** Event and sensor pipelines; running on small single-board computers; a long-established library of community nodes.
- **Weak at:** No built-in LLM workflow model; AI features depend on third-party packages whose maintenance varies. Flow JSON is hard to review in large diffs.
- **What people say:** Commenters praise Node-RED as impressive once learned, useful for building small services entirely in the editor and as a teaching tool. One finds it more accessible than noflo.js, which had a more complicated toolchain.
- **Links:** [Home](https://nodered.org/docs/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=9997190) · [2](https://news.ycombinator.com/item?id=9996068)

### node-red-contrib-ollama

**library** · by community · memory need unknown · runs on cpu, apple · licence: MIT · released 2024-03 · maintained

- **What it does:** A set of Node-RED nodes that send chat and generation requests to a local Ollama server from inside a flow.
- **Good at:** Calling a local Ollama model from an existing Node-RED flow without writing code.
- **Weak at:** Covers only the Ollama API; features follow the package's own release cycle, not Ollama's.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://registry.npmjs.org/node-red-contrib-ollama)

### Sim Studio (Sim)

**tool-app** · by Sim · memory need unknown · runs on cpu, apple · licence: Apache-2.0 (per the simstudio npm package; core licence not confirmed on a fetched page) · released 2025-03 · maintained

- **What it does:** Open-source agent workspace with a visual workflow canvas, integrations and model providers, which the site says can be self-hosted.
- **Good at:** Visual agent workflows with self-hosting on one machine.
- **Weak at:** The npm CLI package has not been released since mid-2025, so check the main project for activity before adopting.
- **What people say:** Commenters describe Sim Studio as an open-source clone of n8n. A 2026 thread also covers an allegation that a startup forked it without proper attribution, which commenters treat as a licensing lapse.
- **Links:** [Home](https://www.sim.ai/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=48888655) · [2](https://news.ycombinator.com/item?id=47617535) · [3](https://news.ycombinator.com/item?id=47616019)

### Windmill

**tool-app** · by Windmill Labs · memory need unknown · runs on cpu, apple · licence: Open-source core (AGPL-3.0 per upstream; not confirmed on a fetched page); windmill-cli is Apache-2.0 · released unknown · active

- **What it does:** Code-first platform that runs scripts and workflows written in several languages, with a web UI built on top. The site describes it as open source and easy to self-host.
- **Good at:** Turning Python or TypeScript scripts into scheduled jobs and internal apps; Git-based collaboration.
- **Weak at:** Code-first, so it suits developers more than no-code users. LLM steps need a model server elsewhere.
- **What people say:** Commenters are unsure what Windmill is for. One says the site does not make a clear use case obvious, and another says it is more focused on internal tools than on code-first pipelines. Another praises its developer experience and scaling, calling it a modern take on Huginn.
- **Links:** [Repo](https://github.com/windmill-labs/windmill) · [Home](https://docs.windmill.dev/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=38385048) · [2](https://news.ycombinator.com/item?id=37752911) · [3](https://news.ycombinator.com/item?id=37275135)

### Rivet (Ironclad)

**tool-app** · by Ironclad · memory need unknown · runs on cpu, apple · licence: MIT · released 2023-09 · stale

- **What it does:** Visual graph editor for prompts, agents and tool calls, with a TypeScript core library that runs the same graphs in code.
- **Good at:** Designing prompt and agent graphs visually and running them from code.
- **Weak at:** The last core library release on npm is from mid-2025, so long-term upkeep is unclear; check before adopting.
- **What people say:** In a reply, a Rivet developer says users work in three ways: agents that only need tools, agents with a lightweight V8 or WebAssembly sandbox, and other setups. This comes from the project side, not an independent user.
- **Links:** [Home](https://rivet.ironcladapp.com/docs)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50382348)

## Where to watch

- <https://docs.n8n.io/>
- <https://docs.flowiseai.com/>
- <https://docs.langflow.org/>
- <https://docs.dify.ai/en/getting-started/install-self-hosted/docker-compose>
- <https://nodered.org/docs/>
- <https://flows.nodered.org/>
- <https://docs.windmill.dev/>
- <https://kestra.io/docs/installation>
