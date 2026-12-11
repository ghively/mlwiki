# Self-hosted dashboards and business intelligence (Grafana, Apache Superset, Evidence, Lightdash, Dash)

*Family: [Runtimes, tooling & serving](README.md) · 5 entries · maturity: mature · researched 2026-12-11*

Self-hostable tools that connect to databases or metric stores and present charts and dashboards to people. They run on a server or a developer machine, and most are viewed in a browser.

**Uses:** Operational dashboards over time-series metrics and logs for a team; Internal reporting dashboards that query a SQL data warehouse; Analyst-written data reports kept in Git and published as pages; A custom interactive data app for one team, written in Python; Self-service exploration of a database by people who do not write code

## State of play

Several tools in this group have long release histories. Apache Superset has PyPI releases from 2019, Grafana's core open source projects have been under AGPLv3 since 2021, and Dash has PyPI releases from 2017. Newer code-first entries such as Evidence and Lightdash build dashboards from SQL and dbt-style project files, which is a different workflow from point-and-click BI. Dash is a developer framework rather than a finished BI product, so it suits teams that write code.

## What's still missing

Metabase and Redash were on the candidate list but their licence statements could not be read from the official pages reachable, so they are left out. Grafana's first release date was not found on its official pages, so it is recorded as unknown. Query speed on large warehouses was not tested, and the licence and release fields come from the official pages and package registries named in the links.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Apache Superset](#apache-superset) | tool-app | 1 GB | ≤16 GB | cpu | Apache-2.0 | maintained |
| [Dash](#dash) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [Evidence](#evidence) | tool-app | 0.5 GB | ≤16 GB | cpu | MIT | maintained |
| [Grafana](#grafana) | tool-app | 0.5 GB | ≤16 GB | cpu | AGPL-3.0 | active |
| [Lightdash](#lightdash) | tool-app | 1 GB | ≤16 GB | cpu | MIT | active |

## Entries

### Apache Superset

**tool-app** · by The Apache Software Foundation · not applicable params · needs about 1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2019-09 · maintained

- **What it does:** Open source data exploration and visualization platform that builds charts and dashboards on top of SQL databases.
- **Good at:** Building charts and dashboards on top of SQL databases, with a database connection section and a list of database drivers in its official docs.
- **Weak at:** Running it means operating a Python web service together with a metadata database. The official docs have separate installation, configuration and security sections for that setup.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/apache/superset) · [Home](https://superset.apache.org/)

### Dash

**library** · by Plotly · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017-06 · active

- **What it does:** Python framework for building reactive web apps, developed by Plotly, used to put interactive charts and controls around data.
- **Good at:** Building custom interactive dashboards entirely in Python, with callbacks that link inputs to chart outputs. The official docs have sections on interactivity and callbacks.
- **Weak at:** Each dashboard is a Python application with its own server, so it is a developer tool rather than a point-and-click BI product.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://dash.plotly.com/)

### Evidence

**tool-app** · by Evidence (company behind evidence.dev) · not applicable params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-11 · maintained

- **What it does:** Open source framework for building data reports and dashboards from SQL queries and Markdown pages, with components for charts and tables.
- **Good at:** Keeping reports as Markdown and SQL files in Git, so changes can be reviewed and versioned like software. The official site describes Git integration.
- **Weak at:** Pages are written as code, so people who do not edit files get less from it. The open source framework is separate from the hosted platform that the official site also offers.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://evidence.dev/)

### Grafana

**tool-app** · by Grafana Labs · not applicable params · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 · released unknown · active

- **What it does:** Open source server and web interface that lets people query, visualize, alert on and explore metrics, logs and traces from the data sources it is connected to.
- **Good at:** Dashboards that pull from many kinds of data source at once through data source plugins, with alerting on the same queries.
- **Weak at:** The licence is AGPLv3, so a modified version offered over a network carries source obligations. Enterprise features are under a separate Enterprise licence, as the official pages describe.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/grafana/grafana) · [Home](https://grafana.com/docs/grafana/latest/)

### Lightdash

**tool-app** · by Lightdash · not applicable params · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2022-05 · active

- **What it does:** Business intelligence tool with interactive dashboards and a metrics catalogue. The official site offers it as open source self-hosted software and as a cloud service.
- **Good at:** Working from dbt project definitions, so metrics defined in dbt models can be used as dashboard fields. The API documentation lists dbt sources and dbt manifests.
- **Weak at:** Core features are open source, but the official pricing page lists paid cloud plans and enterprise features beyond that core.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://www.lightdash.com/)

## Where to watch

- <https://grafana.com/docs/grafana/latest/whatsnew/>
- <https://grafana.com/licensing/>
- <https://superset.apache.org/docs/intro/>
- <https://docs.evidence.dev/>
- <https://dash.plotly.com/>
