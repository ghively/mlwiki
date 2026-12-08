# Process mining (pm4py)

*Family: [Time series, tabular & classic ML](README.md) · 9 entries · maturity: moving-fast · researched 2026-12-02*

Reads event logs (case ID, activity, timestamp) from business systems and discovers, checks and analyses the real process behind them, such as a process map or conformance against a model.

**Uses:** discovering how an order-to-cash or ticket process really runs; finding bottlenecks and rework loops; conformance checking against a designed process; predicting next activity or remaining time; object-centric analysis across orders, items and deliveries

## State of play

The open-source core is pm4py (Python, AGPL-3.0 with a separate commercial licence from Process Intelligence Solutions), the Java ProM framework with its plug-ins (GPL core, LGPL plug-ins), and bupaR in R. Object-centric process mining (OCEL) is the active research front, and pm4py now offers extras for OCEL, LLM querying and drift. Rust4PM brings a fast core and Python bindings. Commercial tools such as Celonis are cloud products and out of scope; Fluxicon Disco is proprietary desktop software with a trial, mentioned for context only. Apromore's open-source Core edition repository is archived. Process mining runs on CPU and mostly needs RAM proportional to the log size.

## What's still missing

Few open predictive process-monitoring models are maintained: I found no usable maintained open repo or Hugging Face model for next-activity prediction, and the Hub holds only a few event-log datasets.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [Alignments and token-replay conformance checking (methods)](#alignments-and-token-replay-conformance-checking-methods) | classical-method | 1 GB | ≤16 GB | cpu | n/a (algorithms) | active |
| [bupaR (bupaverse)](#bupar-bupaverse) | library | 1 GB | ≤16 GB | cpu | MIT | maintained |
| [Disco (Fluxicon)](#disco-fluxicon) | tool-app | 4 GB | ≤16 GB | cpu | proprietary, paid (buy button on site; terms not stated on the page I read) | maintained |
| [Inductive Miner, Alpha Miner and Heuristics Miner (discovery algorithms)](#inductive-miner-alpha-miner-and-heuristics-miner-discovery-algorithms) | classical-method | 0.5 GB | ≤16 GB | cpu | n/a (algorithms, implemented in pm4py and ProM) | active |
| [Object-centric event logs (OCEL) and object-centric discovery](#object-centric-event-logs-ocel-and-object-centric-discovery) | classical-method | 2 GB | ≤16 GB | cpu | n/a (data standard and algorithms; implementations in pm4py and Rust4PM) | moving-fast |
| [pm4py](#pm4py) | library | 2 GB | ≤16 GB | cpu | AGPL-3.0 (commercial licence also sold) | active |
| [ProM](#prom) | tool-app | 4 GB | ≤16 GB | cpu | GPL core, LGPL plug-ins | maintained |
| [Rust4PM](#rust4pm) | library | 1 GB | ≤16 GB | cpu, browser | Apache-2.0 | active |
| [Apromore Core (open-source edition)](#apromore-core-open-source-edition) | tool-app | 4 GB | ≤16 GB | cpu | LGPL-3.0 | stale |

## Entries

### Alignments and token-replay conformance checking (methods)

**classical-method** · by community (Adriansyah, van Dongen, van der Aalst) · needs about 1 GB of memory (estimate) · runs on cpu · licence: n/a (algorithms) · released 2011 · active

- **What it does:** Compares logged behaviour to a reference model, either by replaying tokens on a Petri net (fast, approximate) or by computing optimal alignments (exact, slower).
- **Good at:** Finding deviations from the designed process.
- **Weak at:** Alignments can be slow on large nets.
- **What people say:** Users of pm4py's alignment and token-replay code have reported bugs: a token-replay diagnostics call returned empty output, best_worst_cost ignored the supplied model cost function, and an alignments call raised a TypeError on a None value.
- **Links:** [Repo](https://github.com/process-intelligence-solutions/pm4py)
- **Discussion:** [1](https://github.com/process-intelligence-solutions/pm4py/issues/444) · [2](https://github.com/process-intelligence-solutions/pm4py/issues/75) · [3](https://github.com/process-intelligence-solutions/pm4py/issues/61)
- **Popularity:** 1,091 GitHub stars · licence on record: AGPL-3.0

### bupaR (bupaverse)

**library** · by Hasselt University · needs about 1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2017 · maintained

- **What it does:** The core R package for business process analysis that handles event logs in tidyverse style, with companion packages for process maps and statistics.
- **Good at:** Exploratory analysis of event logs with the R tidyverse.
- **Weak at:** R only; fewer conformance algorithms than pm4py.
- **What people say:** Users report that bupaR's event-log creation is slow on large tables, with one reporting that a very large dataset took hours to convert.
- **Links:** [Repo](https://github.com/bupaverse/bupaR)
- **Discussion:** [1](https://github.com/bupaverse/bupaR/issues/34)
- **Popularity:** 62 GitHub stars
- **Discussions that name it:** [1](https://github.com/bupaverse/bupaR/issues/28) · [2](https://github.com/bupaverse/bupaR/issues/72)

### Disco (Fluxicon)

**tool-app** · by Fluxicon · needs about 4 GB of memory (estimate) · runs on cpu · licence: proprietary, paid (buy button on site; terms not stated on the page I read) · released 2011 · maintained

- **What it does:** A desktop process-mining tool that builds animated process maps from CSV, Excel, MXML and XES logs, with filtering and statistics.
- **Good at:** Fast, polished exploration of large logs with a very approachable interface.
- **Weak at:** Closed-source and commercial; Windows and macOS only; limited algorithm depth.
- **Research note (no link, unverified):** Listed because many analysts use it as the friendly entry point; it advertises importing data sets with millions of events and ships a sandbox.
- **Links:** [Home](https://fluxicon.com/disco/)

### Inductive Miner, Alpha Miner and Heuristics Miner (discovery algorithms)

**classical-method** · by community (van der Aalst; Leemans; Weijters) · needs about 0.5 GB of memory (estimate) · runs on cpu · licence: n/a (algorithms, implemented in pm4py and ProM) · released 2004 · active

- **What it does:** Algorithms that turn an event log into a process model: Alpha finds causal patterns, Heuristics Miner copes with noise, Inductive Miner guarantees a sound model.
- **Good at:** Producing readable Petri nets or process trees from logs.
- **Weak at:** Struggles on noisy or very varied real logs without filtering.
- **What people say:** An issue in pm4py reports alignments declaring a non-relaxed-sound workflow net on an Inductive Miner model (#132), a reminder to check model soundness.
- **Links:** [Repo](https://github.com/process-intelligence-solutions/pm4py)
- **Discussion:** [1](https://github.com/process-intelligence-solutions/pm4py/issues/132)
- **Popularity:** 1,091 GitHub stars · licence on record: AGPL-3.0

### Object-centric event logs (OCEL) and object-centric discovery

**classical-method** · by community (OCEL standard, Aachen and Eindhoven groups) · needs about 2 GB of memory (estimate) · runs on cpu · licence: n/a (data standard and algorithms; implementations in pm4py and Rust4PM) · released 2020 · moving-fast

- **What it does:** Extends process mining to events that touch several objects (an order, its items and a delivery) so one log can describe real multi-object processes.
- **Good at:** Capturing real ERP data without flattening it into one case notion.
- **Weak at:** Tooling and visualisation are still maturing.
- **What people say:** pm4py's own issue list shows a request to add a POWL 2.0 choice-graph inductive miner (#547), a sign that the research front keeps moving.
- **Links:** [Repo](https://github.com/process-intelligence-solutions/pm4py)
- **Discussion:** [1](https://github.com/process-intelligence-solutions/pm4py/issues/547)
- **Popularity:** 1,091 GitHub stars · licence on record: AGPL-3.0

### pm4py

**library** · by Process Intelligence Solutions (PIS) / Fraunhofer FIT origins · needs about 2 GB of memory (estimate) · runs on cpu · licence: AGPL-3.0 (commercial licence also sold) · released 2018 · active

- **What it does:** A Python process-mining library for discovery (Alpha, Inductive, Heuristics Miner), conformance checking (alignments, token replay), object-centric logs, social networks, drift and trace clustering, plus optional LLM and Polars extras.
- **Good at:** The most complete open-source process-mining toolkit in Python, with a wide algorithm catalogue and pandas integration.
- **Weak at:** AGPL licence is a problem for closed-source embedding; Windows C++ build and dependency problems have been reported.
- **What people say:** Issues cover missing dependencies (#389), an InvalidVersion import error (#365), C++ compiler requirements on Windows (#153) and vulnerabilities in dependencies (#308), pointing to packaging as the main pain point.
- **Links:** [Repo](https://github.com/process-intelligence-solutions/pm4py)
- **Discussion:** [1](https://github.com/process-intelligence-solutions/pm4py/issues/389) · [2](https://github.com/process-intelligence-solutions/pm4py/issues/365) · [3](https://github.com/process-intelligence-solutions/pm4py/issues/153)
- **Popularity:** 1,091 GitHub stars · licence on record: AGPL-3.0
- **How it works, from the project's page** (picked by a model, not rewritten): “PM4Py: A process mining library for Python.” [source](https://github.com/process-intelligence-solutions/pm4py)
- **Discussions that name it:** [1](https://news.ycombinator.com/item?id=22707366) · [2](https://news.ycombinator.com/item?id=22707164) · [3](https://github.com/process-intelligence-solutions/pm4py/issues/444) · [4](https://github.com/process-intelligence-solutions/pm4py/issues/117)

### ProM

**tool-app** · by Eindhoven University of Technology and community · needs about 4 GB of memory (estimate) · runs on cpu · licence: GPL core, LGPL plug-ins · released 2004 · maintained

- **What it does:** An extensible Java framework with a GUI where every process-mining technique is a plug-in; ProM 6.16 and ProM Lite 1.4 are listed on the site.
- **Good at:** The widest range of academic algorithms, from discovery to conformance and simulation.
- **Weak at:** Dated user interface, Java 8 era runtime, steep learning curve.
- **Research note (no link, unverified):** The standard research workbench; the project site says it is free to download and plug-ins can be contributed by researchers.
- **Links:** [Home](https://promtools.org/)

### Rust4PM

**library** · by community (Aaron Küsters, RWTH Aachen) · needs about 1 GB of memory (estimate) · runs on cpu, browser · licence: Apache-2.0 · released 2023 · active

- **What it does:** A Rust process-mining library with Python and web bindings, strong on object-centric event data and fast importing.
- **Good at:** Fast OCEL processing and web or WebAssembly deployment.
- **Weak at:** Young project with a smaller algorithm set.
- **What people say:** A contributor proposed adding Criterion benchmarking and dhat heap profiling to track Rust4PM performance.
- **Links:** [Repo](https://github.com/aarkue/rust4pm)
- **Discussion:** [1](https://github.com/aarkue/rust4pm/pull/51)
- **Popularity:** 42 GitHub stars · licence on record: Apache-2.0

### Apromore Core (open-source edition)

**tool-app** · by Apromore · needs about 4 GB of memory (estimate) · runs on cpu · licence: LGPL-3.0 · released 2015 · stale

- **What it does:** A web-based process-mining platform whose open-source Core edition offered discovery, filtering and conformance on a self-hosted server.
- **Good at:** A self-hosted web UI for process mining.
- **Weak at:** The GitHub repository is archived and the newer features sit in a commercial product.
- **Research note (no link, unverified):** Not sampled in this sweep; archived status is the main thing to know.
- **Links:** [Repo](https://github.com/apromore/ApromoreCore)
- **Popularity:** 143 GitHub stars · licence on record: LGPL-3.0
- **Discussions that name it:** [1](https://github.com/apromore/ApromoreCore/pull/1072) · [2](https://github.com/apromore/ApromoreCore/pull/1008)

## Where to watch

- process-intelligence-solutions/pm4py
- promtools.org
- bupaverse
- Process mining workshop (ICPM)
- r/datascience
