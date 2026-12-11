# Durable execution and workflow engines for agents (Temporal, Restate, DBOS, Hatchet, Inngest, LangGraph checkpointers)

*Family: [Agent frameworks, MCP & local AI apps](README.md) · 13 entries · maturity: moving-fast · researched 2026-12-10*

Engines and libraries that save each completed step of an agent or workflow, so a run survives crashes, waits for people or timers, and resumes without repeating finished work.

**Uses:** Resume a long agent run after a crash without repeating finished model or tool calls; Pause an agent for a human approval and continue hours or days later; Retry failed tool calls with backoff and record each attempt; Run scheduled or queued agent jobs on a machine the user controls; Keep conversation state per thread with a local SQLite or Postgres store

## State of play

Durable execution has moved from data-pipeline tools into agent frameworks, and most mainstream engines now advertise AI agent use cases. Temporal and Dapr are the most established open options, while Restate, DBOS and Hatchet are newer and easier to start with on a single machine. LangGraph checkpointers cover the common case of a single agent graph that must pause for a person and resume. Simple queues such as Celery and RQ remain useful but do not record step history. Most entries here need a database or a broker running beside the agent, so the setup cost is larger than a plain script. Whether these tools work with local OpenAI-compatible model servers depends on the SDK that calls the model, and was not confirmed for each entry.

## What's still missing

Licences differ a lot: Inngest server is under a source-available licence with delayed publication, and the Restate server licence was not confirmed here, so both need checking before commercial use. Several entries have no measured memory footprint, so none is given. Local model integration is not confirmed for most orchestrators. Temporal and Inngest official pages could not be opened, so their claims rest on PyPI, npm and search summaries.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apache Airflow](#apache-airflow) | tool-app | ? | ? | cpu | Apache-2.0 (PyPI metadata) | active |
| [Celery](#celery) | library | ? | ? | cpu | BSD-3-Clause (project documentation) | active |
| [Dapr and Dapr Agents](#dapr-and-dapr-agents) | tool-app | ? | ? | cpu | Apache-2.0 (Dapr Agents PyPI classifier; the Dapr runtime is an open CNCF project) | active |
| [DBOS Transact](#dbos-transact) | library | ? | ? | cpu | MIT (PyPI metadata) | active |
| [Hatchet](#hatchet) | tool-app | ? | ? | cpu | MIT (per the project documentation) | active |
| [Inngest (self-hosted server and SDKs)](#inngest-self-hosted-server-and-sdks) | tool-app | ? | ? | cpu | Server and CLI under the Server Side Public License with delayed publication to Apache-2.0 after three years; SDKs under Apache-2.0 (per the project README as summarised by search) | active |
| [LangGraph checkpointers (MemorySaver, SqliteSaver, PostgresSaver)](#langgraph-checkpointers-memorysaver-sqlitesaver-postgressaver) | library | ? | ? | cpu | MIT (PyPI metadata for langgraph and the SQLite and Postgres checkpoint packages) | active |
| [Prefect](#prefect) | tool-app | ? | ? | cpu | Apache-2.0 (PyPI classifier) | active |
| [Restate](#restate) | tool-app | ? | ? | cpu | unknown for the server (licence not confirmed); the TypeScript SDK is MIT per the npm registry record | active |
| [RQ (Redis Queue)](#rq-redis-queue) | library | ? | ? | cpu | BSD-2-Clause (PyPI metadata) | active |
| [Temporal (Python SDK and self-hosted server)](#temporal-python-sdk-and-self-hosted-server) | library | ? | ? | cpu | MIT (Python SDK per PyPI metadata; the core server is described as MIT by the vendor) | active |
| [Trigger.dev (self-hosted)](#triggerdev-self-hosted) | tool-app | ? | ? | cpu | Apache-2.0 (per the company site and third-party listings reviewed by search) | active |
| [ControlFlow](#controlflow) | library | ? | ? | cpu | unknown (no licence field in the PyPI metadata reviewed) | stale |

## Entries

### Apache Airflow

**tool-app** · by Apache Software Foundation · memory need unknown · runs on cpu · licence: Apache-2.0 (PyPI metadata) · released 2017-05 · active

- **What it does:** A platform to write, schedule and monitor batch data pipelines as directed graphs of tasks. Its project site describes an AI provider package for LLM and agent tasks.
- **Good at:** Scheduled batch jobs, such as nightly indexing or evaluation runs of local agents, with a web UI and many integrations.
- **Weak at:** Built for batch scheduling rather than interactive agent loops. Its scheduler latency and per-task overhead make it a poor fit for fast step-by-step agents.
- **What people say:** Stack Overflow questions ask how to choose between Airflow and Apache Beam for scheduled batch jobs, what the default login is after a first install, how to raise task parallelism and concurrency, and how to reload DAGs without restarting the web server.
- **Links:** [Home](https://airflow.apache.org/)
- **Discussion:** [1](https://stackoverflow.com/questions/50249759) · [2](https://stackoverflow.com/questions/66160780) · [3](https://stackoverflow.com/questions/56370720) · [4](https://stackoverflow.com/questions/43606311)

### Celery

**library** · by Celery project · memory need unknown · runs on cpu · licence: BSD-3-Clause (project documentation) · released 2009-04 · active

- **What it does:** A distributed task queue for Python. Workers pull jobs from a broker such as Redis or RabbitMQ, with retries, scheduled tasks and result backends.
- **Good at:** Simple background jobs for a web app or script, with a long track record and wide deployment.
- **Weak at:** Not a durable workflow engine: there is no replay of a process and no built-in pause for human input. Agent state must be stored by the app itself.
- **What people say:** One commenter says they recently moved from Celery to Hatchet.
- **Links:** [Home](https://docs.celeryq.dev/en/stable/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46329049)

### Dapr and Dapr Agents

**tool-app** · by Dapr (CNCF graduated project) · memory need unknown · runs on cpu · licence: Apache-2.0 (Dapr Agents PyPI classifier; the Dapr runtime is an open CNCF project) · released 2025-03 · active

- **What it does:** A runtime that gives services and AI agents durable workflows, state, pub/sub and retries behind a sidecar API. Dapr Agents is a Python framework on top of it for agent workflows.
- **Good at:** Running agents next to existing microservices on Kubernetes, with retries, timers and human approval steps built in.
- **Weak at:** Needs sidecars and a cluster-style setup, which is heavy for one local machine. Agent-level features are newer than the workflow runtime.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://dapr.io/)

### DBOS Transact

**library** · by DBOS · memory need unknown · runs on cpu · licence: MIT (PyPI metadata) · released 2024-08 · active

- **What it does:** A lightweight Python and TypeScript library that makes ordinary functions durable by saving their state in Postgres. Workflows, steps, queues and a small UI are provided without a separate workflow server.
- **Good at:** Adding durability to an existing Python program with a few decorators, and reliable queues on top of Postgres that the app may already run.
- **Weak at:** Tied to Postgres as the state store. The agent-specific guidance is newer than the core library and is less battle-tested than a dedicated engine.
- **What people say:** Commenters recommend it for durable workflows that run locally on Postgres, calling it MIT-licensed. A commenter warns that an unofficial .NET port using the official-looking package name on NuGet is not official.
- **Links:** [Home](https://docs.dbos.dev/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=47885691) · [2](https://news.ycombinator.com/item?id=47330572) · [3](https://news.ycombinator.com/item?id=49700934)

### Hatchet

**tool-app** · by Hatchet · memory need unknown · runs on cpu · licence: MIT (per the project documentation) · released 2024-01 · active

- **What it does:** A task and workflow platform for AI agents, durable workflows and background tasks, with SDKs for Python, TypeScript, Go and Ruby. It runs on PostgreSQL and can be self-hosted or used through a cloud service.
- **Good at:** A small infrastructure footprint, since PostgreSQL is the only hard dependency, and a clear retry and durable execution model with a dashboard.
- **Weak at:** Needs a running engine and workers, so it is more than a library. Its performance characteristics under heavy load depend on the Postgres setup and are not measured here.
- **What people say:** A reply, apparently from the Hatchet team, says the goal is the best developer experience and that the platform supports both DAGs and workflows written as code.
- **Links:** [Home](https://docs.hatchet.run/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46477424) · [2](https://news.ycombinator.com/item?id=43577222)

### Inngest (self-hosted server and SDKs)

**tool-app** · by Inngest · memory need unknown · runs on cpu · licence: Server and CLI under the Server Side Public License with delayed publication to Apache-2.0 after three years; SDKs under Apache-2.0 (per the project README as summarised by search) · released 2021-07 · active

- **What it does:** An event-driven durable execution platform: functions are triggered by events, retried on failure, and can sleep or wait for other events. Agents can be written as steps that survive restarts.
- **Good at:** Event-driven agent workflows, step-level retries and an open self-hosting path that can run without a cloud account.
- **Weak at:** The server licence is not plain Apache-2.0 until the delay passes, so legal review is needed before commercial use. Self-hosting support is limited to what the vendor documents.
- **What people say:** One commenter says building an agent support system with Inngest has been wonderful. Another objects that Inngest sends all private data to its servers, and suggests DBOS for privacy.
- **Links:** [Home](https://pypi.org/project/inngest/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=43438585) · [2](https://news.ycombinator.com/item?id=47203457)

### LangGraph checkpointers (MemorySaver, SqliteSaver, PostgresSaver)

**library** · by LangChain · memory need unknown · runs on cpu · licence: MIT (PyPI metadata for langgraph and the SQLite and Postgres checkpoint packages) · released 2024-01 · active

- **What it does:** Checkpointers save the state of a LangGraph graph after each step, keyed by a thread id, so a run can resume, be inspected or be replayed. Interrupts pause a graph for human input and resume later.
- **Good at:** Human-in-the-loop pauses and resume after a crash inside the same agent graph, with SQLite for local use and Postgres for shared deployments.
- **Weak at:** Only covers one graph's state, not general scheduling or retries across services. The in-memory saver loses state on restart, so production needs a database saver.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://docs.langchain.com/oss/python/langgraph/persistence)

### Prefect

**tool-app** · by Prefect Technologies · memory need unknown · runs on cpu · licence: Apache-2.0 (PyPI classifier) · released 2019-03 · active

- **What it does:** A Python workflow orchestration system for scheduled and event-driven flows, with retries, caching and a server with a web UI. It is used for data and ML pipelines and can call agent code as tasks.
- **Good at:** Python-native flow definitions, retries and scheduling with a self-hostable server and an active release history.
- **Weak at:** Built for data pipelines more than for long-lived agent conversations. Human pauses are possible but are not its main design.
- **What people say:** One commenter, who previously used Temporal and now uses Prefect, says both are similar for durable and traced runs, but Prefect seems tailored to AI use cases.
- **Links:** [Home](https://pypi.org/project/prefect/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=45252103)

### Restate

**tool-app** · by Restate · memory need unknown · runs on cpu · licence: unknown for the server (licence not confirmed); the TypeScript SDK is MIT per the npm registry record · released unknown · active

- **What it does:** A durable runtime that records each completed step of a workflow or agent, such as a model call, a tool call or an API call, and resumes from the journal after a failure. It is aimed at AI agents and backend services.
- **Good at:** Long-running agents that wait for people, webhooks or timers without holding a process, and a built-in UI to inspect and restart executions.
- **Weak at:** Server licence must be checked before any commercial use. Smaller community and fewer third-party guides than Temporal.
- **What people say:** One commenter has used it for durable execution and found the TypeScript SDK easy to use. A DBOS co-founder argues that Restate, which runs as a service, needs a separate worker and server, while DBOS is a lighter library.
- **Links:** [Home](https://docs.restate.dev/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46328302) · [2](https://news.ycombinator.com/item?id=43539956)

### RQ (Redis Queue)

**library** · by RQ project · memory need unknown · runs on cpu · licence: BSD-2-Clause (PyPI metadata) · released 2013-12 · active

- **What it does:** A small Python library that queues jobs in Redis or Valkey and runs them in worker processes, with retries and scheduled jobs.
- **Good at:** Very simple background jobs with little setup when Redis is already present.
- **Weak at:** Not durable in the workflow sense: no step history, no replay and no built-in human pause. Long agent runs need custom state handling.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://python-rq.org/)

### Temporal (Python SDK and self-hosted server)

**library** · by Temporal Technologies · memory need unknown · runs on cpu · licence: MIT (Python SDK per PyPI metadata; the core server is described as MIT by the vendor) · released 2022-03 · active

- **What it does:** A durable workflow engine: workflow code is replayed from a saved event history, so a process crash or a long wait does not lose progress. The Python SDK provides workflows, activities and signals, and vendor docs list an OpenAI Agents SDK integration for agent loops.
- **Good at:** Long waits such as human approvals, retries with backoff and exactly-once style progress across crashes. Mature tooling and a large user base.
- **Weak at:** Needs a separate server and a database to run, and workflow code must be written to be deterministic on replay, which adds learning cost. Heavy for a single laptop with one small agent.
- **What people say:** One commenter calls Temporal's durable execution its main value, since its decorators keep functions running through failures. Another uses it to handle durable state when orchestrating across several backends. A third says a higher-level workflow tool gives better end-to-end observability and debugging.
- **Links:** [Home](https://pypi.org/project/temporalio/)
- **Discussion:** [1](https://news.ycombinator.com/item?id=44750709) · [2](https://news.ycombinator.com/item?id=46771548) · [3](https://news.ycombinator.com/item?id=47432223)

### Trigger.dev (self-hosted)

**tool-app** · by Trigger.dev · memory need unknown · runs on cpu · licence: Apache-2.0 (per the company site and third-party listings reviewed by search) · released unknown · active

- **What it does:** A platform for running long background tasks and AI agent jobs in TypeScript, with retries, queues and scheduled runs. The self-hosting docs describe a webapp part with Redis and Postgres and a separate worker part.
- **Good at:** TypeScript teams that want task runs, retries and a dashboard in one open-source package that can be deployed with Docker Compose or Kubernetes.
- **Weak at:** Needs Redis and Postgres plus a worker, which is a multi-service setup for a small agent. TypeScript-first, so Python agents need a bridge.
- **What people say:** Commenters discuss a reported exposure of customer environment variables. One says the vendor disables customer use of the service until a customer's keys are rotated or confirmed.
- **Links:** [Home](https://trigger.dev/docs/self-hosting/overview)
- **Discussion:** [1](https://news.ycombinator.com/item?id=50401332) · [2](https://news.ycombinator.com/item?id=50338333)

### ControlFlow

**library** · by Prefect Technologies · memory need unknown · runs on cpu · licence: unknown (no licence field in the PyPI metadata reviewed) · released 2024-05 · stale

- **What it does:** A Python framework for agentic workflows built around tasks that agents complete, with explicit control over the flow of work. It was an early attempt at a task-first agent API.
- **Good at:** Describing an agent job as a set of tasks with explicit inputs and outputs.
- **Weak at:** Last release in the PyPI record is from early 2025 and there is no sign of recent work, so it should not be picked for new projects without a check. Licence not confirmed.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://pypi.org/project/controlflow/)

## Where to watch

- <https://docs.restate.dev/>
- <https://docs.dbos.dev/>
- <https://docs.hatchet.run/>
- <https://dapr.io/>
- <https://docs.langchain.com/oss/python/langgraph/persistence>
- <https://pypi.org/project/temporalio/>
- <https://pypi.org/project/prefect/>
