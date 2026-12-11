# Observability stacks for metrics, logs and traces (Prometheus, Grafana Loki, OpenTelemetry Collector, VictoriaMetrics, Jaeger)

*Family: [Security & ops](README.md) · 6 entries · maturity: mature · researched 2026-12-11*

Self-hosted systems that collect, store and query machine and application telemetry: metrics, logs and traces. This is the data that anomaly detectors and troubleshooting start from. Each stack covers some of collection, storage, querying and dashboards.

**Uses:** Collecting metrics from a fleet of services with Prometheus scraping and alerting rules; Searching application logs by label, such as service and environment, with LogQL in Grafana; Following a slow request across services in Jaeger from OpenTelemetry spans; Routing traces, metrics and logs from many SDKs through one OpenTelemetry Collector before they reach a backend; Keeping long-term metric history in VictoriaMetrics with PromQL-compatible queries; Zero-configuration dashboards and anomaly alerts on a single host with the Netdata Agent

## State of play

Prometheus, Jaeger and OpenTelemetry are all Cloud Native Computing Foundation projects, and Jaeger has been a graduated project since 2019. The OpenTelemetry Collector is now a common path for sending telemetry into several backends. Metrics, logs and traces are still usually handled by separate tools, with Grafana, VictoriaMetrics and Netdata each covering more than one signal in different ways. Loki reuses Prometheus service discovery, and VictoriaMetrics implements PromQL, so the query models are close.

## What's still missing

No open project in this list stores metrics, logs and traces together under one query language and one retention policy. Each one has its own storage and query model, so correlating signals is done in the dashboard layer. Several of these projects offer Enterprise or cloud editions with features that are not in the open-source build, so the free feature set has to be checked for each one. The OpenTelemetry Collector moves data but does not store it.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Grafana Loki](#grafana-loki) | tool-app | 0.5 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [Jaeger](#jaeger) | tool-app | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Netdata Agent](#netdata-agent) | tool-app | 0.2 GB | ≤16 GB | cpu | GPL-3.0-or-later | active |
| [OpenTelemetry Collector](#opentelemetry-collector) | tool-app | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [Prometheus](#prometheus) | tool-app | 0.5 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [VictoriaMetrics](#victoriametrics) | tool-app | 0.2 GB | ≤16 GB | cpu | Apache-2.0 | active |

## Entries

### Grafana Loki

**tool-app** · by Grafana Labs · not applicable params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released 2019-06 · active

- **What it does:** Log aggregation system. It stores compressed chunks of log streams and indexes only a set of labels for each stream, not the full text of each line. Logs are queried with LogQL, which filters by labels and text and can turn log lines into metrics.
- **Good at:** Storing large log volumes cheaply, because only labels are indexed. It uses the same service discovery as Prometheus, and it works with Grafana dashboards.
- **Weak at:** Because only labels are indexed, text searches that are not narrowed by labels read more data. It stores logs only, so metrics and traces need other tools.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/grafana/loki) · [Home](https://grafana.com/docs/loki/latest/)
- **Popularity:** 29,326 GitHub stars · licence on record: AGPL-3.0

### Jaeger

**tool-app** · by Jaeger Authors; released as open source by Uber Technologies and donated to the Cloud Native Computing Foundation, where it is a graduated project · not applicable params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** Distributed tracing platform for collecting, storing and searching traces that follow one request across services. It is OpenTelemetry compatible and has a web interface for trace search.
- **Good at:** Following one request across many services to find where time is spent or where an error started. Built-in storage options include Cassandra, Elasticsearch, OpenSearch and an in-memory store.
- **Weak at:** It stores traces only. Production storage relies on an external backend such as Cassandra, Elasticsearch or OpenSearch, and the in-memory option keeps nothing after a restart.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/jaegertracing/jaeger) · [Home](https://www.jaegertracing.io/docs/)

### Netdata Agent

**tool-app** · by Netdata (company and open-source project) · not applicable params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: GPL-3.0-or-later · released unknown · active

- **What it does:** Monitoring agent installed on each machine. It collects metrics through more than 2,000 integrations, stores them on the node, and builds dashboards and anomaly-based alerts without per-metric configuration.
- **Good at:** Zero-configuration monitoring of a single host, with dashboards and alerts that appear automatically. Each agent works independently.
- **Weak at:** Views across many nodes rely on the optional Netdata Cloud service, which is separate from the agent. The agent on its own keeps metrics for its own host.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/netdata/netdata) · [Home](https://learn.netdata.cloud/docs/netdata-agent)
- **Popularity:** 81,754 GitHub stars · licence on record: GPL-3.0

### OpenTelemetry Collector

**tool-app** · by OpenTelemetry Authors (Cloud Native Computing Foundation project) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** Vendor-neutral service that receives, processes and exports telemetry: metrics, logs and traces. Pipelines are built from receivers, processors, exporters, connectors and extensions, and it handles formats such as OTLP, Jaeger and Prometheus.
- **Good at:** Collecting telemetry from many language SDKs and sending it to one or more backends from a single place. The default OTLP exporters in the SDKs assume a local collector endpoint.
- **Weak at:** The collector moves and transforms data but does not store or query it, so it needs a backend such as Prometheus or Jaeger. The available components depend on the distribution chosen.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/open-telemetry/opentelemetry-collector) · [Home](https://opentelemetry.io/docs/collector/)

### Prometheus

**tool-app** · by Prometheus Authors (open-source project originally built at SoundCloud) · not applicable params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** Open-source systems monitoring and alerting toolkit. It collects numeric time series from HTTP endpoints on a pull model, stores them in a local time series database, and answers queries written in PromQL. Each series is identified by a metric name and key/value labels.
- **Good at:** Collecting metrics from many services with service discovery, and querying them along any label dimension. Single server nodes are autonomous and do not depend on distributed storage.
- **Weak at:** It is a metrics system and does not store logs or traces. Collection is pull-based over HTTP, so pushing series needs an intermediary gateway.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/prometheus) · [Home](https://prometheus.io/docs/introduction/overview/)

### VictoriaMetrics

**tool-app** · by VictoriaMetrics (company and open-source project) · not applicable params · needs about 0.2 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released unknown · active

- **What it does:** Time series database for Prometheus-style metrics. It accepts data from Prometheus remote write and other protocols, and answers PromQL and MetricsQL queries. Single-node and cluster versions are published under the Apache License 2.0.
- **Good at:** Replacing a Prometheus server for storage and queries with a single binary in single-node mode, and scaling out with the cluster version.
- **Weak at:** It stores metrics only; VictoriaLogs is a separate product. The docs mark some features, such as downsampling, as Enterprise features, and the single-node version does not support multitenancy.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/VictoriaMetrics/VictoriaMetrics) · [Home](https://docs.victoriametrics.com/)

## Where to watch

- <https://prometheus.io/download/>
- <https://grafana.com/docs/loki/latest/release-notes/>
- <https://opentelemetry.io/docs/collector/>
- <https://docs.victoriametrics.com/victoriametrics/changelog/>
- <https://www.jaegertracing.io/docs/>
- <https://learn.netdata.cloud/docs/netdata-agent>
