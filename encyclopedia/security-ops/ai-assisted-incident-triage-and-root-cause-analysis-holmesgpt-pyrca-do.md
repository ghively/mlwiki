# AI-assisted incident triage and root-cause analysis (HolmesGPT, PyRCA, DoWhy root-cause attribution)

*Family: [Security & ops](README.md) · 5 entries · maturity: moving-fast · researched 2026-12-11*

Tools that take an alert or an anomaly and try to name its likely cause. Some are LLM agents that read alerts, logs and cluster or cloud state through a model the user chooses. Others are statistical methods that rank upstream metrics or nodes in a causal graph by how much they explain an anomaly in a target metric.

**Uses:** Triaging a Kubernetes or cloud alert with an agent that reads logs, metrics and resource state; Ranking upstream metrics that explain a latency or error anomaly in a service graph; Attributing a change in a business or system KPI to the factors that moved; Building a causal graph from observational metrics before running root-cause attribution on it

## State of play

LLM incident agents are recent: HolmesGPT's first release on PyPI is from July 2025 and its latest release is from November 2026, and its provider list names several hosted model services alongside Ollama. Statistical root-cause tooling is older and mostly library code: DoWhy's graphical causal model module documents anomaly attribution, distribution-change attribution and feature relevance, while causal-learn supplies causal discovery for building the graph. PyRCA from Salesforce is a metric-based root-cause library, but its last PyPI release is from June 2023. CausalNex, a Bayesian-network toolkit, was declared end-of-life by its maintainer in June 2026.

## What's still missing

None of the tools checked here was verified to run its LLM agent fully offline on a local model. The only local runtime named on HolmesGPT's provider list is Ollama, and how well small local models handle incident work is not documented by these projects. The statistical methods depend on a causal graph, which is often unknown or wrong for a real system. The pages reviewed describe the APIs but do not report accuracy on a common set of incidents.

## At a glance

| Name | Kind | Memory (est.) | Tier | Runs on | Licence | Status |
|---|---|---|---|---|---|---|
| [causal-learn](#causal-learn) | library | 0.1 GB | ≤16 GB | cpu | MIT | active |
| [DoWhy graphical causal models: root-cause and anomaly attribution](#dowhy-graphical-causal-models-root-cause-and-anomaly-attribution) | library | 0.1 GB | ≤16 GB | cpu | MIT | maintained |
| [HolmesGPT](#holmesgpt) | tool-app | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | active |
| [CausalNex](#causalnex) | library | 0.1 GB | ≤16 GB | cpu | Apache-2.0 | stale |
| [PyRCA (sfr-pyrca)](#pyrca-sfr-pyrca) | library | 0.1 GB | ≤16 GB | cpu | BSD-3-Clause | stale |

## Entries

### causal-learn

**library** · by PyWhy community (causal-learn project) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2021-11 · active

- **What it does:** Python package for causal discovery from observational data. It implements constraint-based, score-based, constrained functional, permutation-based and Granger causality methods, plus utilities for independence tests, score functions and graph operations.
- **Good at:** Producing candidate causal graphs from metric or observational data, which can then be used as input for root-cause attribution.
- **Weak at:** Discovery rests on assumptions such as no hidden confounders, and the output is a graph rather than a root cause. Some of the discovery methods are slow on many variables.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/py-why/causal-learn) · [Home](https://causal-learn.readthedocs.io/en/latest/)
- **Popularity:** 1,732 GitHub stars · licence on record: MIT

### DoWhy graphical causal models: root-cause and anomaly attribution

**library** · by PyWhy community (DoWhy project) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: MIT · released 2019-07 · maintained

- **What it does:** Feature of the DoWhy causal inference library. Given a causal graph and a fitted graphical causal model, its anomaly attribution estimates how much each upstream node contributes to an anomaly in a target node, using counterfactual reasoning and Shapley values. The same root-causing section covers attributing distributional changes and feature relevance.
- **Good at:** Explaining an anomaly in a target metric by contribution of each upstream node, with the attribution scores summing to the outlier score. The user guide documents the workflow and API for each method.
- **Weak at:** It needs a causal graph, either written by hand or learned from data, and non-root nodes must use invertible noise models such as additive noise. The example settings differ between documented versions, so the installed version has to be checked against its API reference.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/py-why/dowhy) · [Home](https://www.pywhy.org/dowhy/main/user_guide/causal_tasks/root_causing_and_explaining/anomaly_attribution.html)
- **Popularity:** 8,426 GitHub stars · licence on record: MIT

### HolmesGPT

**tool-app** · by HolmesGPT project, a CNCF sandbox project (copyright held by HolmesGPT a Series of LF Projects, LLC) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2025-07 · active

- **What it does:** Open-source site reliability agent that investigates production incidents across Kubernetes, virtual machines, cloud services and databases. It connects to metrics, logs and cloud provider access as data sources, can run in the background as an operator that notifies a chat channel, and with a GitHub integration can open pull requests for the fixes it finds.
- **Good at:** Investigating an alert by pulling data from several sources in one run, with the model provider chosen from a list that includes Ollama for local models. The package description states that it has read-only access and respects role-based access control.
- **Weak at:** Its investigations depend on a language model, and most providers on its list are hosted services. The project's own docs name Ollama as the only local model runtime on that list. Output quality depends on the model chosen and was not measured here.
- **What people say:** No community discussion linked yet.
- **Links:** [Home](https://holmesgpt.dev/latest/)

### CausalNex

**library** · by McKinsey (QuantumBlack) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: Apache-2.0 · released 2020-01 · stale

- **What it does:** Python toolkit for causal reasoning with Bayesian networks. It covers learning network structure from data, adding expert knowledge to it, and running inference on the fitted network.
- **Good at:** Encoding domain knowledge as structure constraints on a Bayesian network and querying the fitted network for probabilities of related variables.
- **Weak at:** The repository states that the project reached end of life on 24 June 2026 and receives no further fixes or security patches, so it is kept here as a reference for the approach rather than a dependable dependency.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/mckinsey/causalnex) · [Home](https://causalnex.readthedocs.io/en/latest/)
- **Popularity:** 2,492 GitHub stars

### PyRCA (sfr-pyrca)

**library** · by Salesforce (documentation copyright salesforce.com, inc.; package author Salesforce Research Warden AIOps) · not applicable params · needs about 0.1 GB of memory (estimate) · runs on cpu · licence: BSD-3-Clause · released 2023-04 · stale

- **What it does:** Python library for metric-based root cause analysis. It identifies metrics that are anomalous alongside an observed failure, using methods such as epsilon-diagnosis, and runs graph-based analyzers such as RCD and HT, plus Bayesian inference over a topology or causal graph. It also includes causal discovery with the PC algorithm, a simulation package, a benchmark module and a Dash-based dashboard for time-series analysis and graph editing.
- **Good at:** Packaging several metric root-cause methods and causal discovery in one library, with an end-to-end pipeline and a results object that can be exported.
- **Weak at:** The latest PyPI release is from June 2023, so compatibility with current Python and dependency versions is not confirmed. The PyPI package is named sfr-pyrca, because the name pyrca on PyPI belongs to an unrelated package. The documentation does not state a licence, so the licence above is taken from the PyPI metadata.
- **What people say:** No community discussion linked yet.
- **Links:** [Repo](https://github.com/salesforce/PyRCA) · [Home](https://opensource.salesforce.com/PyRCA/latest/index.html)

## Where to watch

- <https://holmesgpt.dev/latest/>
- <https://pypi.org/project/holmesgpt/>
- <https://opensource.salesforce.com/PyRCA/latest/index.html>
- <https://pypi.org/project/sfr-pyrca/>
- <https://www.pywhy.org/dowhy/main/user_guide/causal_tasks/root_causing_and_explaining/anomaly_attribution.html>
- <https://pypi.org/project/causal-learn/>
