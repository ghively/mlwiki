# LLM application tracing and observability (Langfuse, Arize Phoenix, Opik)

*Family: [Runtimes, tooling & serving](README.md) · 7 entries · maturity: moving-fast · researched 2026-12-05*

Records traces of LLM apps and agents (prompts, outputs, tool calls, latency, token use, cost, errors) on a server you run yourself, and adds dashboards, datasets and evaluation on top.

**Uses:** debugging what an agent actually did step by step; tracking token use, cost and latency per call; running LLM-as-judge evaluations on datasets or live traffic; keeping prompts and traces on your own machines instead of a SaaS; watching a local model server (Ollama, vLLM) in production

## State of play

The field has settled on OpenTelemetry as the wire format: Phoenix (via OpenInference), OpenLIT, OpenLLMetry, Laminar, MLflow and Opik all accept or emit OTel spans, so instrumentation is fairly portable between backends. Langfuse is the most widely used self-hosted platform; it was bought by ClickHouse in January 2026 and says the core stays MIT, with a few enterprise features (in ee folders) behind a licence key. Its v3 stack needs Postgres, ClickHouse, Redis and S3-style storage, which makes it heavier than the old Postgres-only v2. Arize Phoenix is the lightest full UI (one container, SQLite by default) but is under the Elastic License 2.0, which is source-available, not OSI open source. Opik (Comet) and Laminar are Apache-2.0 but run several services. MLflow added tracing and GenAI evaluation to its existing Apache-2.0 tracking server. Helicone, an Apache-2.0 proxy-style tool, went into maintenance mode after Mintlify bought it in March 2026, so it is left out. Licence traps: Phoenix (ELv2) and the ee folders of Langfuse.

## What's still missing

There is no small single-binary trace viewer that a solo developer can point a local agent at with no database stack; Phoenix with SQLite comes closest. Evaluation still mostly means calling an LLM judge, and sharing traces between tools beyond raw OTel spans is still rough.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Arize Phoenix](#arize-phoenix) | tool-app | 1 GB | ≤16 GB | cpu | Elastic License 2.0 (source-available, not OSI open source) | active |
| [Laminar](#laminar) | tool-app | 4 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Langfuse](#langfuse) | tool-app | 6 GB | ≤16 GB | cpu | MIT core; ee folders under a separate commercial licence | active |
| [MLflow Tracing](#mlflow-tracing) | library | 1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [OpenLIT](#openlit) | tool-app | 3 GB | ≤16 GB | cpu, nvidia, amd | Apache-2.0 | active |
| [OpenLLMetry](#openllmetry) | library | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Opik](#opik) | tool-app | 6 GB | ≤16 GB | cpu | Apache-2.0 | active |

## Entries

### Arize Phoenix

**tool-app** · by Arize AI · needs about 1 GB of memory (estimate) · runs on cpu · licence: Elastic License 2.0 (source-available, not OSI open source) · released 2023 · active

- **What it does:** Tracing and evaluation app built on OpenTelemetry and OpenInference, with datasets, experiments, a prompt playground and LLM-judge evals.
- **Good at:** Light to run: one container or pip install, SQLite by default and Postgres for production; good notebook workflow; no feature gates when self-hosted.
- **Weak at:** ELv2 forbids offering it as a hosted service; OpenInference attributes differ from the OTel GenAI conventions; it is a Python package with many dependencies.
- **What people say:** An early user recommended it to anyone building with LLMs. In a Langfuse thread, one developer said they picked Langfuse over Phoenix because of Python dependency conflicts.
- **Links:** [Repo](https://github.com/Arize-ai/phoenix) · [Home](https://arize.com/docs/phoenix/self-hosting)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37765954) · [2](https://news.ycombinator.com/item?id=42441258)
- **How it works, from the project's page** (picked by a model, not rewritten): “Arize Phoenix is Arize's open-source AI observability platform designed for experimentation, evaluation, and troubleshooting.” [source](https://github.com/Arize-ai/phoenix)

### Laminar

**tool-app** · by Laminar · needs about 4 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2024 · active

- **What it does:** Rust-based open-source tracing and evaluation platform for AI agents, with OTel-native SDKs, SQL queries over traces, dashboards, evals and alerts.
- **Good at:** Fast trace ingest and full-text search; a light docker compose stack for local use; SQL access for agents and scripts.
- **Weak at:** Smaller community; production setup uses the larger compose file with Postgres and ClickHouse.
- **What people say:** Hacker News commenters liked the Rust stack and topic analysis, but questioned pricing tiers and whether semantic search over traces stays cheap at high volume.
- **Links:** [Repo](https://github.com/lmnr-ai/lmnr)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41451698)

### Langfuse

**tool-app** · by Langfuse (part of ClickHouse since 2026) · needs about 6 GB of memory (estimate) · runs on cpu · licence: MIT core; ee folders under a separate commercial licence · released 2023 · active

- **What it does:** Self-hostable LLM engineering platform: tracing, prompt management, datasets, evaluations and dashboards, with Python and TypeScript SDKs and OpenTelemetry intake.
- **Good at:** Broad framework integrations, a polished trace UI, datasets and edge-case testing; Docker Compose for one machine and Helm for clusters.
- **Weak at:** v3 needs Postgres, ClickHouse, Redis and blob storage, so it is heavy for a laptop; some admin features are enterprise-only; prompt management is basic.
- **What people say:** Users on Hacker News call it easy to set up and a go-to tracing tool, and value self-hosting for sensitive data. Others found install bugs, a slow trace API for bulk reads, extra dependencies in v3 and thin prompt management; some worried about the ClickHouse acquisition.
- **Links:** [Repo](https://github.com/langfuse/langfuse) · [Home](https://langfuse.com/self-hosting)
- **Discussion:** [1](https://news.ycombinator.com/item?id=46656552) · [2](https://news.ycombinator.com/item?id=42441258)
- **When to use it, from the project's page** (picked by a model, not rewritten): “AI Observability: Instrument your app and start ingesting traces to Langfuse, thereby tracking LLM calls and other relevant logic in your app such as retrieval, embedding, or agent actions.” [source](https://github.com/langfuse/langfuse)

### MLflow Tracing

**library** · by MLflow project (Databricks) · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2018 · active

- **What it does:** The MLflow tracking server now records OpenTelemetry-based traces for LLM apps and agents, with automatic tracing for many frameworks and built-in LLM-judge evaluation.
- **Good at:** One server for classic ML experiments and LLM traces; runs locally with a single command; broad autolog support.
- **Weak at:** The UI is less focused on LLM debugging than dedicated tools; large traces at scale need a proper database backend.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/mlflow/mlflow)

### OpenLIT

**tool-app** · by OpenLIT · needs about 3 GB of memory (estimate) · runs on cpu, nvidia, amd · licence: Apache-2.0 · released 2024-04 · active

- **What it does:** OpenTelemetry-native observability for LLM apps: an SDK that auto-instruments providers and vector DBs, plus a ClickHouse-backed dashboard, with GPU metrics for local inference.
- **Good at:** Plain OTel output that also works with Grafana or other backends; monitors NVIDIA, AMD and Intel GPU use next to traces.
- **Weak at:** Needs ClickHouse for its own UI; fewer evaluation and dataset features than Langfuse or Opik.
- **What people say:** On Hacker News some questioned why a separate tool and UI was needed when OTel aims to send data to one place, and found the README unclear; others compared it with OpenLLMetry, OpenInference and Langtrace.
- **Links:** [Repo](https://github.com/openlit/openlit)
- **Discussion:** [1](https://news.ycombinator.com/item?id=40167461)
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenLIT is an open-source intelligence layer for AI ROI, built as an AI agent and LLM observability platform on OpenTelemetry.” [source](https://github.com/openlit/openlit)

### OpenLLMetry

**library** · by Traceloop · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2023-10 · active

- **What it does:** Set of OpenTelemetry instrumentations and an SDK that emit standard spans for LLM providers, frameworks and vector DBs, to send to any OTel backend.
- **Good at:** No new backend needed: export to Grafana, an OTel Collector or any of the self-hosted tools above; traces vector DB and HTTP calls next to LLM calls.
- **Weak at:** Only instrumentation; you still need a backend and UI to store and view traces.
- **What people say:** Hacker News commenters liked that it traces vector DB calls and other requests alongside prompts, useful for RAG. Others called the space very crowded and asked for more languages and destinations.
- **Links:** [Repo](https://github.com/traceloop/openllmetry)
- **Discussion:** [1](https://news.ycombinator.com/item?id=37843907)
- **How it works, from the project's page** (picked by a model, not rewritten): “OpenLLMetry is a set of extensions built on top of OpenTelemetry that gives you complete observability over your LLM application.” [source](https://github.com/traceloop/openllmetry)

### Opik

**tool-app** · by Comet · needs about 6 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2024-09 · active

- **What it does:** Open-source platform to trace, evaluate and monitor LLM apps and agents, with datasets, LLM-judge metrics, a pytest integration, dashboards and a prompt optimizer.
- **Good at:** Full feature set under Apache-2.0 when self-hosted; many integrations plus OpenTelemetry intake; CI-friendly evaluation.
- **Weak at:** Local stack runs many services (MySQL, Redis, ClickHouse, ZooKeeper, MinIO); Java backend; heavier than Phoenix for a single user.
- **What people say:** Hacker News commenters found it promising for local use with Ollama, but one hit a connection error in the Ollama notebook. Others asked why it did not adopt OpenTelemetry directly and how it differs from Phoenix and DeepEval.
- **Links:** [Repo](https://github.com/comet-ml/opik) · [Home](https://www.comet.com/docs/opik/self-host/local_deployment)
- **Discussion:** [1](https://news.ycombinator.com/item?id=41567192)

## Where to watch

- Langfuse GitHub releases and changelog
- Arize Phoenix GitHub releases
- OpenTelemetry GenAI semantic conventions
- Opik GitHub releases
- Hacker News Show HN posts on LLM observability
